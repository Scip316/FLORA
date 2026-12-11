"""Query the bounded AChE assay-response prototype or its source evidence.

This command does not predict human risk, food residues or product safety.
Analysis definitions live in the chemical-health topic notebook.
"""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "EDA/scripts"))
from notebook_support import load_module


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cas", required=True, help="One exact chemical CAS")
    parser.add_argument("--assay", type=int, help="A deposited PubChem AChE assay ID")
    parser.add_argument("--concentration", type=float, help="Nominal assay concentration, not a body dose")
    parser.add_argument("--unit", default="uM")
    parser.add_argument("--purpose", default="assay_response", choices=["assay_response", "human_risk", "mixture"])
    parser.add_argument("--evidence", action="store_true", help="Retrieve source-qualified mechanisms/reference contexts")
    parser.add_argument("--model", type=Path, default=ROOT / "data/derived/T1/malathion_case/assay_response_model.json")
    args = parser.parse_args(argv)
    case = load_module("malathion_case")
    if args.evidence:
        import pandas as pd
        evidence = pd.read_csv(case.EVIDENCE, dtype=str, keep_default_na=False)
        references = pd.read_csv(case.REFERENCES, dtype=str, keep_default_na=False)
        selected = evidence[evidence.chemical_casrn.map(lambda value: args.cas in value.split(";"))]
        result = {"casrn": args.cas, "status": "evidence_found" if len(selected) else "unknown",
                  "human_risk_level": None, "evidence": selected.to_dict("records"),
                  "reference_context": references[references.casrn.eq(args.cas)].to_dict("records"),
                  "limits": case.MODEL_LIMITS}
    else:
        if args.assay is None or args.concentration is None:
            parser.error("Assay-response queries require --assay and --concentration")
        try:
            model = case.read_model(args.model.resolve())
            result = case.predict_assay_response(model, args.cas, args.assay, args.concentration,
                                                 args.unit, purpose=args.purpose)
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
    return result


if __name__ == "__main__":
    main()
