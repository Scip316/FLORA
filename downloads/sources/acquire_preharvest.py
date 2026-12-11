"""Acquire the bounded pre-harvest research plan without changing earlier batches."""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import tempfile
import urllib.request
from datetime import datetime, timezone

import acquire as shared

ROOT = shared.PROJECT_ROOT
PLAN = ROOT / "research notes/acquisition/preharvest_source_plan.csv"
MANIFEST = ROOT / "research notes/acquisition/preharvest_source_manifest.csv"
RAW = ROOT / "data/raw/preharvest"
FIELDS = ["asset_id", "source_id", "file_name", "url", "landing_url", "kind",
          "status", "local_file", "bytes", "sha256", "content_type", "last_modified",
          "retrieved_at_utc", "error", "user_agent"]


def target_for(row, raw_root=None):
    if not re.fullmatch(r"[A-Z0-9_]+", row["asset_id"]):
        raise ValueError("Invalid asset identifier")
    name = row["file_name"]
    if not name or Path(name).name != name or "/" in name or "\\" in name:
        raise ValueError("Asset filename must be a basename")
    if row["kind"] not in {"html", "pdf", "dat"} or Path(name).suffix != "." + row["kind"]:
        raise ValueError("Unexpected asset kind/extension")
    if not row["url"].startswith("https://"):
        raise ValueError("Only explicit HTTPS routes are supported")
    directory = RAW if raw_root is None else Path(raw_root)
    return shared.resolve_target(row, directory / row["asset_id"] / name)


def validate_content(path, row):
    content = path.read_bytes()
    if not content:
        raise ValueError("Empty source")
    if row["kind"] == "html":
        if b"<html" not in content[:5000].lower() and b"<!doctype html" not in content[:5000].lower():
            raise ValueError("Expected an HTML reference snapshot")
    else:
        shared.validate(path, row["file_name"])
    if row["kind"] == "pdf":
        from pypdf import PdfReader
        from pypdf.errors import PdfReadError
        try:
            book = PdfReader(path)
            if not book.pages:
                raise ValueError("PDF has no readable pages")
            text = " ".join((page.extract_text() or "") for page in book.pages).casefold()
        except PdfReadError as error:
            raise ValueError("Unreadable PDF") from error
    else:
        text = content.decode("utf-8-sig", errors="replace").casefold()
    text = " ".join(text.split())
    for marker in row.get("required_markers", "").split(";"):
        if marker and marker.casefold() not in text:
            raise ValueError("Missing expected source marker: " + marker)
    return content


def acquire_one(row, previous, raw_root=None, validate_extra=None):
    result = {key: row.get(key, "") for key in FIELDS}
    result.update(status="failed", retrieved_at_utc=datetime.now(timezone.utc).isoformat())
    try:
        directory = RAW if raw_root is None else Path(raw_root)
        target = target_for(row, directory)
        old = previous.get(row["asset_id"])
        if target.exists():
            content = validate_content(target, row)
            if validate_extra is not None:
                validate_extra(content, row)
            if not old or old["url"] != row["url"] or old["sha256"] != hashlib.sha256(content).hexdigest():
                raise ValueError("Existing raw snapshot has no matching URL/hash; refusing overwrite")
            if int(old["bytes"]) != len(content):
                raise ValueError("Existing snapshot size disagrees with manifest")
            return old
        directory.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".staging_", dir=directory) as staging:
            temporary = Path(staging) / row["file_name"]
            agent = row.get("user_agent", "")
            request = urllib.request.Request(row["url"], headers={"User-Agent": agent}) if agent else row["url"]
            with urllib.request.urlopen(request, context=shared.CONTEXT, timeout=40) as response:
                result["content_type"] = response.headers.get("Content-Type", "")
                result["last_modified"] = response.headers.get("Last-Modified", "")
                size = 0
                with temporary.open("wb") as output:
                    while chunk := response.read(1024 * 1024):
                        size += len(chunk)
                        if size > shared.LIMIT:
                            raise ValueError("Streaming source exceeds acquisition limit")
                        output.write(chunk)
            content = validate_content(temporary, row)
            if validate_extra is not None:
                validate_extra(content, row)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise ValueError("Destination appeared during acquisition; refusing overwrite")
            temporary.rename(target)
        result.update(status="acquired", local_file=target.relative_to(ROOT).as_posix(),
                      bytes=len(content), sha256=hashlib.sha256(content).hexdigest(), error="")
    except (OSError, ValueError, TimeoutError) as error:
        result["error"] = type(error).__name__ + ": " + str(error)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--assets", nargs="+")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    plan = shared.read_csv(PLAN)
    identifiers = [row["asset_id"] for row in plan]
    if len(set(identifiers)) != len(identifiers):
        parser.error("Duplicate asset IDs in source plan")
    if args.assets:
        if set(args.assets) - set(identifiers):
            parser.error("Unknown asset IDs")
        plan = [row for row in plan if row["asset_id"] in args.assets]
    if args.sample:
        wanted = {"PHREEQC_DAT", "CAMEO_AMMONIUM", "LABEL_SULFUR"}
        plan = [row for row in plan if row["asset_id"] in wanted]
    for row in plan:
        target_for(row)
    if args.dry_run:
        print(json.dumps({"assets": [row["asset_id"] for row in plan], "network": False, "writes": False}))
        return
    previous = {row["asset_id"]: row for row in shared.read_csv(MANIFEST)} if MANIFEST.exists() else {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda row: acquire_one(row, previous), plan))
    previous.update({row["asset_id"]: row for row in results})
    temporary = MANIFEST.with_suffix(".csv.part")
    shared.write_csv(temporary, list(previous.values()), FIELDS)
    temporary.replace(MANIFEST)
    print(json.dumps({"expected": len(plan), "acquired": sum(r["status"] == "acquired" for r in results),
                      "failed": [{"asset_id": r["asset_id"], "error": r["error"]}
                                 for r in results if r["status"] != "acquired"]}, indent=2))
    if any(row["status"] != "acquired" for row in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
