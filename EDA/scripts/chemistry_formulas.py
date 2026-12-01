"""Export existing molecular formulas and cross-check a bounded PubChem sample.

This creates identity/formula references, not reaction predictions or toxicity labels.
Source fields, ambiguous CAS matches and missing structures remain explicit.
"""
import csv
import hashlib
import json
from pathlib import Path

import pandas as pd
import eda

ROOT = eda.PROJECT_ROOT
OUT = ROOT / "EDA/tables/chemistry"
WORKBOOK = ROOT / "data/raw/DB005/OFT3.0 export repository.xlsx"
MANIFEST = ROOT / "research notes/acquisition/chemistry_formula_manifest.csv"
TARGETS = ROOT / "research notes/acquisition/chemistry_formula_targets.csv"


def exact_cas(row):
    values = {eda.cas_normalize(row.get(key, "")) for key in ["Inventory.CASNumber", "CAS number"]}
    values.discard(None)
    return next(iter(values)) if len(values) == 1 else ""


def formula_options(reference, casrn):
    selected = reference[reference.casrn.eq(casrn)] if casrn else reference.iloc[:0]
    options = sorted(set(selected.molecular_formula) - {""})
    return options, len(selected)


def crosscheck_status(confirmed, formula, options):
    if not confirmed:
        return "CAS_synonym_unconfirmed"
    if not options:
        return "PubChem_only_no_exact_CAS_formula_in_export"
    if formula in options:
        return "same_formula_string" if len(options) == 1 else "matches_one_of_multiple_reference_formulas_review"
    return "formula_strings_differ_review_required"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    validation = OUT / "validation.json"
    if validation.exists():
        validation.unlink()
    paths = [WORKBOOK, MANIFEST, TARGETS, Path(__file__).resolve(),
             ROOT / "EDA/scripts/eda.py", ROOT / "EDA/tables/preharvest/epa_ingredient_summary.csv"]
    before = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    source = pd.read_excel(WORKBOOK, sheet_name="REF_SUB", dtype=str, keep_default_na=False)
    if not source["Document UUID"].is_unique:
        raise ValueError("Duplicate reference-substance identifiers")
    reference = source[["Document UUID", "ReferenceSubstanceName",
                        "MolecularStructuralInfo.MolecularFormula",
                        "MolecularStructuralInfo.SmilesNotation",
                        "MolecularStructuralInfo.InChIKey"]].copy()
    reference.columns = ["reference_uuid", "name_original", "molecular_formula", "smiles_original", "inchikey_original"]
    reference["casrn"] = source.apply(exact_cas, axis=1)
    reference["formula_status"] = reference.molecular_formula.map(lambda x: "source_formula_present" if x else "missing_unknown")
    reference["source"] = "DB005 REF_SUB; original fields preserved; formulas are not toxicity classifications"
    targets = pd.read_csv(TARGETS, dtype=str, keep_default_na=False)
    manifest = pd.read_csv(MANIFEST, dtype=str, keep_default_na=False)
    if not targets.casrn.is_unique or not manifest.asset_id.is_unique:
        raise ValueError("Duplicate requested/asset identities")
    assets = manifest.set_index("asset_id").to_dict("index")
    acquired = manifest[manifest.status.eq("acquired")]
    for row in acquired.itertuples(index=False):
        path = ROOT / row.local_file
        if hashlib.sha256(path.read_bytes()).hexdigest() != row.sha256 or path.stat().st_size != int(row.bytes):
            raise ValueError("API snapshot hash/size mismatch")
        paths.append(path)
        before[str(path.relative_to(ROOT))] = row.sha256
    results = []
    for target in targets.itertuples(index=False):
        asset_id = "PC_" + target.casrn.replace("-", "_") + "_PROPERTIES"
        asset = assets.get(asset_id)
        if not asset or asset["status"] != "acquired":
            results.append({"query_casrn": target.casrn, "requested_name": target.name,
                            "identity_status": "property_lookup_failed_or_missing", "query_scope": target.scope})
            continue
        payload = json.loads((ROOT / asset["local_file"]).read_text(encoding="utf-8"))
        options, count = formula_options(reference, target.casrn)
        properties = payload["PropertyTable"]["Properties"]
        if not properties:
            raise ValueError("Acquired property response has no candidates")
        for item in properties:
            syn_id = "PC_CID_" + str(item["CID"]) + "_SYNONYMS"
            synonyms = assets.get(syn_id)
            confirmed = False
            if synonyms and synonyms["status"] == "acquired":
                data = json.loads((ROOT / synonyms["local_file"]).read_text(encoding="utf-8"))
                confirmed = any(target.casrn in info.get("Synonym", [])
                                for info in data["InformationList"]["Information"])
            results.append({
                "query_casrn": target.casrn, "requested_name": target.name, "query_scope": target.scope,
                "pubchem_cid": item["CID"], "molecular_formula": item.get("MolecularFormula", ""),
                "molecular_weight_g_mol_original": item.get("MolecularWeight", ""),
                "smiles": item.get("SMILES", ""), "inchikey": item.get("InChIKey", ""),
                "iupac_name": item.get("IUPACName", ""),
                "identity_status": "CAS_synonym_corroborated" if confirmed else "CAS_synonym_unconfirmed",
                "returned_candidate_count": len(properties), "exact_CAS_OFT_records": count,
                "OFT_formula_options": " | ".join(options),
                "formula_comparison": crosscheck_status(confirmed, item.get("MolecularFormula", ""), options),
                "property_source_url": asset["url"], "synonym_source_url": synonyms["url"] if synonyms else "",
                "limits": "Formula/structure reference only; no product purity, occurrence, reaction or toxicity inferred",
            })
    candidates = pd.DataFrame(results)
    if set(candidates.query_casrn) != set(targets.casrn):
        raise ValueError("Requested chemical inventory not reconciled")
    ingredient = pd.read_csv(ROOT / "EDA/tables/preharvest/epa_ingredient_summary.csv", dtype=str, keep_default_na=False)
    coverage = []
    for _, row in ingredient.iterrows():
        options, count = formula_options(reference, row.casrn)
        coverage.append({
            "pc_code": row.pc_code, "ingredient_name": row["name"], "casrn": row.casrn,
            "CAS_status": row.cas_status, "exact_CAS_OFT_records": count,
            "formula_option_count": len(options), "formula_options": " | ".join(options),
            "formula_status": "CAS_unresolved" if not row.casrn else
                "no_formula_available_unknown" if not options else
                "one_source_formula" if len(options) == 1 else "multiple_source_formulas_review",
        })
    coverage = pd.DataFrame(coverage)
    reference.to_csv(OUT/"oft_formula_reference.csv", index=False, encoding="utf-8-sig")
    candidates.to_csv(OUT/"pubchem_formula_candidates.csv", index=False, encoding="utf-8-sig")
    coverage.to_csv(OUT/"pesticide_formula_coverage.csv", index=False, encoding="utf-8-sig")
    summary = {
        "reference_rows": len(reference),
        "OFT_populated_formula_rows": int(reference.molecular_formula.ne("").sum()),
        "OFT_populated_SMILES_rows": int(reference.smiles_original.ne("").sum()),
        "OFT_populated_InChIKey_rows": int(reference.inchikey_original.ne("").sum()),
        "requested_PubChem_chemicals": len(targets), "returned_candidate_rows": len(candidates),
        "CAS_corroborated_candidate_rows": int(candidates.identity_status.eq("CAS_synonym_corroborated").sum()),
        "formula_comparison_states": candidates.formula_comparison.fillna("unavailable").value_counts().to_dict(),
        "pesticide_PC_codes": len(coverage), "pesticide_formula_states": coverage.formula_status.value_counts().to_dict(),
        "acquired_API_assets": len(acquired), "failed_API_assets": int(manifest.status.ne("acquired").sum()),
        "limits": "Missing, multiple and lexical formula differences remain unresolved; no chemical-reaction or risk model is implied.",
    }
    after = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    if before != after:
        raise ValueError("Input changed during formula export")
    pd.DataFrame([{"path": key, "sha256": value} for key, value in before.items()]).to_csv(
        OUT/"input_manifest.csv", index=False, encoding="utf-8-sig")
    (OUT/"summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    validation.write_text(json.dumps({"status": "passed", "inputs_unchanged": True,
        "source_hashes_verified": True, "all_requested_CAS_retained": True,
        "reference_ids_unique": True, "PC_rows_preserved": len(coverage) == len(ingredient),
        "tables": {"oft_formula_reference": len(reference), "pubchem_formula_candidates": len(candidates),
                   "pesticide_formula_coverage": len(coverage)}}, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
