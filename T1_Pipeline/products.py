"""Search verified retail identities and compare source-qualified fruit listings."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "EDA/scripts"))
from notebook_support import load_module, source_sha256


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--role", choices=["growing_input", "fruit"])
    show = commands.add_parser("show")
    show.add_argument("product_id")
    compare = commands.add_parser("compare-fruits")
    compare.add_argument("product_ids", nargs="+")
    trace = commands.add_parser("trace")
    trace.add_argument("--product", required=True)
    trace.add_argument("--fruit", required=True)
    args = parser.parse_args(argv)
    catalogue = load_module("retail_catalogue")
    out = catalogue.OUTPUT / "sample" if args.sample else catalogue.OUTPUT
    try:
        validation = json.loads((out / "validation.json").read_text(encoding="utf-8"))
        if validation.get("status") != "passed" or validation.get("source_code_sha256") != source_sha256(Path(catalogue.__file__)):
            raise ValueError("Rebuild the catalogue against the current source")
        inputs = catalogue.pd.read_csv(out / "input_manifest.csv", dtype=str, keep_default_na=False)
        for row in inputs.itertuples():
            source = (ROOT / row.path).resolve()
            if not source.is_relative_to(ROOT) or catalogue.digest(source) != row.sha256:
                raise ValueError("Source changed or is missing; rebuild the catalogue")
        products = catalogue.pd.read_csv(out / "products.csv", dtype=str, keep_default_na=False)
        declarations = catalogue.pd.read_csv(out / "declarations.csv", dtype=str, keep_default_na=False)
        claims = catalogue.pd.read_csv(out / "listing_claims.csv", dtype=str, keep_default_na=False)
        if args.command == "search":
            found = catalogue.search_products(products, args.query, args.role)
            result = {"status": "matches_found" if len(found) else "unknown", "matches": found.to_dict("records"), "limits": catalogue.LIMITS}
        elif args.command == "show":
            row = catalogue.select_product(products, args.product_id)
            result = {"product": row.to_dict(), "declarations": declarations[declarations.product_id.eq(args.product_id)].to_dict("records"), "human_risk_level": None, "limits": catalogue.LIMITS}
        elif args.command == "compare-fruits":
            result = catalogue.compare_fruits(products, args.product_ids)
        else:
            result = catalogue.trace_product(products, claims, declarations, args.product, args.fruit)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
    # ASCII escapes preserve Unicode source text in JSON on Windows code pages.
    print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
    return result


if __name__ == "__main__":
    main()
