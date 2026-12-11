"""One entry point for the project's bounded, source-specific acquisition plans."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCES = Path(__file__).resolve().parent / "sources"
BATCHES = {
    "scientific": "acquire.py",
    "chemistry": "acquire_chemistry.py",
    "manufacturer": "acquire_manufacturer_sources.py",
    "preharvest": "acquire_preharvest.py",
    "health-case": "acquire_health_case.py",
    "retail": "acquire_retail_catalogue.py",
    "product-chemistry": "acquire_product_chemistry.py",
    "collection": "acquire_retail_collection.py",
    "reaction-health": "acquire_reaction_health.py",
    "product-chain": "acquire_product_chain.py",
    "linked": "acquire_linked_databases.py",
    "evidence-extension": "acquire_evidence_extension.py",
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", choices=["list", "all", *BATCHES])
    parser.add_argument("options", nargs=argparse.REMAINDER,
                        help="Options for the selected source; use BATCH --help")
    args = parser.parse_args(argv)
    options = args.options[1:] if args.options[:1] == ["--"] else args.options
    if args.batch == "list":
        if options:
            parser.error("list does not take source options")
        for name in BATCHES:
            print(name)
        return 0
    if args.batch == "all" and options not in ([], ["--dry-run"]):
        parser.error("all supports only --dry-run; select a batch for source-specific options")
    selected = list(BATCHES) if args.batch == "all" else [args.batch]
    failures = []
    for name in selected:
        print("Acquisition batch: " + name, flush=True)
        result = subprocess.run([sys.executable, "-B", str(SOURCES / BATCHES[name]), *options], cwd=ROOT)
        if result.returncode:
            failures.append(name)
    if failures:
        print("Failed batches: " + ", ".join(failures), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
