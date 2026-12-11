"""Acquire an explicit FairPrice/manufacturer pilot; no catalogue-wide crawl."""
import argparse
import json
import sys

import acquire as shared
import acquire_preharvest as snapshots

ROOT = shared.PROJECT_ROOT
PLAN = ROOT / "research notes/acquisition/retail_source_plan.csv"
MANIFEST = ROOT / "research notes/acquisition/retail_source_manifest.csv"
RAW = ROOT / "data/raw/retail_catalogue"


def validate_product_snapshot(content, row):
    # Reuse the single notebook adapter before publishing a catalogue snapshot.
    sys.path.insert(0, str(ROOT / "EDA/scripts"))
    from notebook_support import load_module
    catalogue = load_module("retail_catalogue")
    try:
        text = content.decode("utf-8")
        if row["role"] in {"growing_input", "fruit"}:
            catalogue.parse_fairprice(text, row)
        elif row["role"] == "manufacturer":
            catalogue.parse_manufacturer(text, row["asset_id"])
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError("Source product schema/identity failed: " + str(error)) from error


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", nargs="+")
    parser.add_argument("--sample", action="store_true", help="One plant input, its manufacturer and one fruit")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    plan = shared.read_csv(PLAN)
    identifiers = [r["asset_id"] for r in plan]
    if len(set(identifiers)) != len(identifiers):
        parser.error("Duplicate source asset IDs")
    if args.assets:
        if set(args.assets) - set(identifiers):
            parser.error("Unknown asset ID")
        plan = [r for r in plan if r["asset_id"] in args.assets]
    if args.sample:
        plan = [r for r in plan if r["asset_id"] in {"FP_175093", "HORTI_ON_100", "FP_13135270"}]
    for row in plan:
        snapshots.target_for(row, RAW)
    if args.dry_run:
        print(json.dumps({"assets": [r["asset_id"] for r in plan], "network": False, "writes": False}))
        return
    previous = {r["asset_id"]: r for r in shared.read_csv(MANIFEST)} if MANIFEST.exists() else {}
    results = []
    # Bounded serial requests: preserve failures, reuse valid snapshots, no retries/crawl expansion.
    for row in plan:
        result = snapshots.acquire_one(row, previous, RAW, validate_product_snapshot)
        previous[row["asset_id"]] = result
        results.append(result)
        temporary = MANIFEST.with_suffix(".csv.part")
        shared.write_csv(temporary, list(previous.values()), snapshots.FIELDS)
        temporary.replace(MANIFEST)
        print(result["asset_id"] + ": " + result["status"], flush=True)
    failures = [{"asset_id": r["asset_id"], "error": r["error"]} for r in results if r["status"] != "acquired"]
    print(json.dumps({"selected": len(plan), "acquired": len(results)-len(failures), "failed": failures}, indent=2))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
