"""Acquire the finite product/chemistry/crop evidence plan, preserving failures."""
import argparse
import json

import acquire as shared
import acquire_preharvest as snapshots

ROOT = shared.PROJECT_ROOT
PLAN = ROOT / "research notes/acquisition/product_chemistry_source_plan.csv"
MANIFEST = ROOT / "research notes/acquisition/product_chemistry_source_manifest.csv"
RAW = ROOT / "data/raw/product_chemistry"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", nargs="+")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    plan = shared.read_csv(PLAN)
    identifiers = [row["asset_id"] for row in plan]
    if len(set(identifiers)) != len(identifiers):
        parser.error("Duplicate source asset IDs")
    if args.assets:
        if set(args.assets) - set(identifiers):
            parser.error("Unknown source asset ID")
        plan = [row for row in plan if row["asset_id"] in args.assets]
    for row in plan:
        snapshots.target_for(row, RAW)
    if args.dry_run:
        print(json.dumps({"assets": [r["asset_id"] for r in plan], "network": False, "writes": False}))
        return
    previous = {r["asset_id"]: r for r in shared.read_csv(MANIFEST)} if MANIFEST.exists() else {}
    results = []
    for row in plan:
        result = snapshots.acquire_one(row, previous, RAW)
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
