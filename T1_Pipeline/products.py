"""Select products, inspect compounds, and query qualified pair/crop evidence."""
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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--collection", action="store_true", help="Use the expanded public farming-product inventory for search/show/compounds")
    mode.add_argument("--chain", action="store_true", help="Trace products, substances, combinations, fruit effects and human-health evidence")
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
    compounds = commands.add_parser("compounds", help="Partial declarations for one growing product")
    compounds.add_argument("product_id")
    health = commands.add_parser("health", help="Source-qualified substance/material health evidence; requires --chain")
    health.add_argument("product_id")
    compatibility = commands.add_parser("compatibility", help="Exact pair evidence plus conditional partner-class findings")
    compatibility.add_argument("product_id")
    compatibility.add_argument("other_product_id")
    compatibility.add_argument("--crop", choices=["orange", "banana", "grape", "other"])
    food = commands.add_parser("food-effects", help="Growing-crop evidence and missing fruit outcome links")
    food.add_argument("product_id")
    food.add_argument("--fruit")
    args = parser.parse_args(argv)
    if args.chain:
        if args.command not in {"search", "show", "compounds", "health", "compatibility", "food-effects", "trace"}:
            parser.error("Product-chain mode supports search/show/compounds/health/compatibility/food-effects/trace")
        chain = load_module("product_chain")
        try:
            tables = chain.load_exports(args.sample)
            product_id = args.product if args.command == "trace" else getattr(args, "product_id", None)
            result = chain.query(tables, args.command, product_id,
                getattr(args, "other_product_id", None), getattr(args, "query", None),
                getattr(args, "fruit", None), getattr(args, "crop", None))
            if args.command == "search" and args.role:
                roles = {"growing_input", "growing_medium"} if args.role == "growing_input" else {args.role}
                result["matches"] = [r for r in result["matches"] if r["role"] in roles]
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
        print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
        return result
    if args.command == "health":
        parser.error("Use --chain health PRODUCT_ID for product-to-health evidence")
    if args.collection:
        if args.command not in {"search", "show", "compounds"}:
            parser.error("Expanded collection currently supports search, show and compounds; pair/crop evidence retains its reviewed inventory")
        collection = load_module("retail_collection")
        try:
            inventory, declarations = collection.load_exports(args.sample)
            result = collection.query(args.command, inventory, declarations,
                getattr(args, "query", None), getattr(args, "product_id", None))
            if args.command == "search" and args.role:
                # The historical growing_input selector also covers substrate inputs.
                roles = {"growing_input", "growing_medium"} if args.role == "growing_input" else {args.role}
                result["matches"] = [r for r in result["matches"] if r["role"] in roles]
                result["status"] = "matches_found" if result["matches"] else "unknown"
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
        print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
        return result
    if args.command in {"compounds", "compatibility", "food-effects"}:
        chemistry = load_module("product_chemistry")
        try:
            tables = chemistry.load_exports(args.sample)
            result = chemistry.query_exports(tables, args.command, args.product_id,
                getattr(args, "other_product_id", None) if args.command == "compatibility" else getattr(args, "fruit", None),
                getattr(args, "crop", None))
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
        print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
        return result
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
