"""Fetch bounded PubChem formula/structure evidence; preserve raw API responses.

No chemical identity is selected from ambiguous search results. Original research
batches are untouched. Use --sample before the full plan.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import ssl
import tempfile
import time
from datetime import datetime, timezone
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/raw/chemistry"
TARGETS = ROOT / "research notes/acquisition/chemistry_formula_targets.csv"
MANIFEST = ROOT / "research notes/acquisition/chemistry_formula_manifest.csv"
FIELDS = ["asset_id", "query_casrn", "url", "status", "local_file", "bytes", "sha256", "retrieved_at_utc", "error"]
PROPERTIES = "MolecularFormula,MolecularWeight,SMILES,InChIKey,IUPACName"


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def fetch_json(asset_id, casrn, url, previous):
    if not re.fullmatch(r"[A-Z0-9_-]+", asset_id):
        raise ValueError("Invalid snapshot identifier")
    if not url.startswith("https://pubchem.ncbi.nlm.nih.gov/rest/pug/"):
        raise ValueError("Only the reviewed public PubChem API is allowed")
    target = RAW / (asset_id + ".json")
    row = dict.fromkeys(FIELDS, "")
    row.update(asset_id=asset_id, query_casrn=casrn, url=url,
               retrieved_at_utc=datetime.now(timezone.utc).isoformat(), status="failed")
    try:
        old = previous.get(asset_id)
        if target.exists():
            data = target.read_bytes()
            if not old or old["url"] != url or old["sha256"] != hashlib.sha256(data).hexdigest():
                raise ValueError("Unmatched existing snapshot; refusing overwrite")
            if int(old["bytes"]) != len(data):
                raise ValueError("Snapshot size mismatch")
            return old, json.loads(data)
        request = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, context=ssl.create_default_context(), timeout=35) as response:
            data = response.read(10*1024*1024+1)
        if len(data) > 10*1024*1024:
            raise ValueError("Response exceeds 10 MiB per-asset limit")
        payload = json.loads(data)
        if not isinstance(payload, dict) or not ({"PropertyTable", "InformationList"} & set(payload)):
            raise ValueError("Unexpected PubChem response schema")
        RAW.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(prefix=".staging_", suffix=".part", dir=RAW, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(data)
        try:
            if target.exists():
                raise ValueError("Snapshot appeared during acquisition")
            temporary.rename(target)
        finally:
            if temporary.exists():
                temporary.unlink()
        row.update(status="acquired", local_file=target.relative_to(ROOT).as_posix(), bytes=len(data),
                   sha256=hashlib.sha256(data).hexdigest())
        return row, payload
    except (OSError, ValueError) as error:
        row["error"] = type(error).__name__ + ": " + str(error)
        return row, None
    finally:
        time.sleep(.4)  # Sequential requests remain below PubChem's published request-rate ceiling.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    targets = read_rows(TARGETS)
    if args.sample:
        targets = targets[:3]
    if len({row["casrn"] for row in targets}) != len(targets):
        parser.error("Duplicate requested CAS values")
    if args.dry_run:
        print(json.dumps({"property_queries": len(targets), "writes": False, "network": False}))
        return
    previous = {row["asset_id"]: row for row in read_rows(MANIFEST)} if MANIFEST.exists() else {}
    results = []
    for target in targets:
        casrn = target["casrn"]
        if not re.fullmatch(r"\d{2,7}-\d{2}-\d", casrn):
            raise ValueError("Invalid CAS syntax")
        asset_id = "PC_" + casrn.replace("-", "_") + "_PROPERTIES"
        url = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/" + casrn + "/property/" + PROPERTIES + "/JSON"
        row, payload = fetch_json(asset_id, casrn, url, previous)
        previous[asset_id] = row
        results.append(row)
        properties = payload.get("PropertyTable", {}).get("Properties", []) if payload else []
        # Each returned candidate is retained. Synonyms corroborate a CAS query,
        # but do not establish the purity/composition of a commercial product.
        for cid in sorted({item["CID"] for item in properties}):
            asset_id = "PC_CID_" + str(cid) + "_SYNONYMS"
            url = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/" + str(cid) + "/synonyms/JSON"
            row, _ = fetch_json(asset_id, casrn, url, previous)
            previous[asset_id] = row
            results.append(row)
        print(json.dumps({"query_casrn": casrn, "returned_candidates": len(properties)}), flush=True)
    temporary = MANIFEST.with_suffix(".csv.part")
    with temporary.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(previous.values())
    temporary.replace(MANIFEST)
    failed = [row for row in results if row["status"] != "acquired"]
    print(json.dumps({"property_queries": len(targets), "expected_assets_from_returned_candidates": len(results),
                      "acquired": len(results)-len(failed), "failed": failed}, indent=2))
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
