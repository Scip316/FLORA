"""Acquire the bounded malathion/malaoxon case; preserve all earlier batches."""
import argparse
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET
import zipfile

import acquire as shared

ROOT = shared.PROJECT_ROOT
PLAN = ROOT / "research notes/acquisition/chemical_health_case_plan.csv"
MANIFEST = ROOT / "research notes/acquisition/chemical_health_case_manifest.csv"
RAW = ROOT / "data/raw/chemical_health"


def target_for(row):
    name, source = row["file_name"], row["source_id"]
    if not source or any(c not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_" for c in source):
        raise ValueError("Invalid source ID")
    if not name or Path(name).name != name or "/" in name or "\\" in name:
        raise ValueError("Source filename must be a basename")
    if not row["url"].startswith("https://"):
        raise ValueError("Only explicit HTTPS sources are supported")
    return shared.resolve_target(row, RAW / source / name)


def validate_case(path, row):
    shared.validate(path, row["file_name"])
    if path.suffix == ".xml":
        article = ET.fromstring(path.read_bytes())
        if article.tag != "article":
            raise ValueError("Expected a JATS article")
        doi = {e.text for e in article.findall(".//article-id[@pub-id-type='doi']")}
        if row["expected_doi"] not in doi:
            raise ValueError("Article DOI mismatch")
    elif path.suffix == ".json":
        value = json.loads(path.read_text(encoding="utf-8"))
        if row["source_id"].startswith("CID_"):
            expected = int(row["source_id"].split("_")[1])
            items = value.get("InformationList", {}).get("Information", [])
            if len(items) != 1 or items[0].get("CID") != expected or not items[0].get("SID"):
                raise ValueError("Expected the exact compound's substance crosswalk")
            return
        if "PC_AssaySubmit" in value:
            assay = value["PC_AssaySubmit"]
            if not assay.get("data"):
                raise ValueError("PubChem response has no substance observations")
        elif "PC_AssayContainer" in value:
            assay = value["PC_AssayContainer"][0]
        else:
            raise ValueError("Expected a PubChem assay response")
        expected = int(row["source_id"].split("_")[1])
        if assay["assay"]["descr"]["aid"]["id"] != expected:
            raise ValueError("PubChem assay ID mismatch")
    elif path.suffix == ".zip":
        with zipfile.ZipFile(path) as outer:
            member = "ehp6993.s002.codeanddata.acco.zip"
            with zipfile.ZipFile(io.BytesIO(outer.read(member))) as inner:
                if "Supplemental Excel File_updated March 29 2021.xlsx" not in inner.namelist():
                    raise ValueError("Expected the published raw-data workbook")


def acquire_one(row, previous):
    target = target_for(row)
    old = previous.get(row["url"])
    if target.exists():
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        if not old or old["local_file"] != target.relative_to(ROOT).as_posix() or old["sha256"] != digest or int(old["bytes"]) != target.stat().st_size:
            raise ValueError("Existing raw snapshot has no matching manifest; refusing overwrite")
        validate_case(target, row)
        return old
    RAW.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".staging_health_", dir=RAW) as folder:
        staged = Path(folder) / row["file_name"]
        request_row = {key: row.get(key, "") for key in ["source_id", "file_name", "url", "landing_url"]}
        result = shared.acquire(request_row, {}, staged)
        if result["status"] != "acquired":
            return result
        try:
            validate_case(staged, row)
        except (ValueError, KeyError, ET.ParseError, zipfile.BadZipFile) as error:
            result.update(status="failed", local_file="", error=str(error))
            return result
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            raise ValueError("Destination appeared during download; refusing overwrite")
        staged.rename(target)
        result["local_file"] = target.relative_to(ROOT).as_posix()
        return result


def acquire_checked(row, previous):
    try:
        return acquire_one(row, previous)
    except (OSError, ValueError, KeyError, ET.ParseError, zipfile.BadZipFile) as error:
        result = {key: row.get(key, "") for key in shared.FIELDS}
        result.update(status="failed", error=type(error).__name__ + ": " + str(error),
                      retrieved_at_utc=datetime.now(timezone.utc).isoformat())
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", nargs="+")
    parser.add_argument("--core", action="store_true", help="Only the twelve sources required by the runnable case")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    plan = shared.read_csv(PLAN)
    identifiers = [row["source_id"] for row in plan]
    if len(set(identifiers)) != len(identifiers):
        parser.error("Duplicate source IDs")
    if args.sources:
        if set(args.sources) - set(identifiers):
            parser.error("Unknown source ID")
        plan = [row for row in plan if row["source_id"] in args.sources]
    if args.core:
        plan = [row for row in plan if row.get("required_for_case") == "true"]
    for row in plan:
        target_for(row)
    if args.dry_run:
        print(json.dumps({"sources": [r["source_id"] for r in plan], "network": False, "writes": False}))
        return
    old = shared.read_csv(MANIFEST) if MANIFEST.exists() else []
    previous = {row["url"]: row for row in old}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(lambda r: acquire_checked(r, previous), plan))
    current = {row["source_id"]: row for row in old}
    current.update({row["source_id"]: row for row in results})
    temporary = MANIFEST.with_suffix(".csv.part")
    shared.write_csv(temporary, list(current.values()), shared.FIELDS)
    temporary.replace(MANIFEST)
    print(json.dumps({"selected": len(plan), "acquired": sum(r["status"] == "acquired" for r in results),
                      "failures": [{"source": r["source_id"], "error": r["error"]} for r in results if r["status"] != "acquired"]}, indent=2))
    if any(r["status"] != "acquired" for r in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
