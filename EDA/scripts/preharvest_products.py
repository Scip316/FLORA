"""Source-linked pre-harvest catalogue, chemistry and hazard EDA.

This exports research evidence, not a trained risk model or application advice.
Original raw files and earlier EDA are read only. Sample/full outputs are separate.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import itertools
import json
import math
from pathlib import Path
import re
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.special import expit

import eda

ROOT = eda.PROJECT_ROOT
OUT = ROOT / "EDA/tables/preharvest"
CURATED = {
    "products": "data/catalogues/preharvest_products.csv",
    "ingredients": "data/catalogues/preharvest_ingredients.csv",
    "hazards": "research notes/notes/preharvest_hazards.csv",
    "interactions": "research notes/notes/preharvest_interactions.csv",
    "source_review": "research notes/catalogues/preharvest_source_review.csv",
}
INPUTS = {
    "epa_products": "EDA/tables/products/epa_active_product_catalogue.csv",
    "epa_ingredients": "EDA/tables/products/epa_active_product_ingredients.csv",
    "epa_sites": "EDA/tables/products/epa_site_selected_crop_candidates.csv",
    "epa_cas": "EDA/tables/identity/epa_pc_cas_crosswalk.csv",
    "fertilisers": "EDA/tables/products/taiwan_fertilizer_products.csv",
    "fertiliser_components": "EDA/tables/products/taiwan_fertilizer_composition_long.csv",
    "mixture_coverage": "EDA/tables/mixtures/panoramix_dose_response_coverage.csv",
    "mixture_definitions": "EDA/tables/mixtures/panoramix_mixture_composition_checks.csv",
}
CROP_BASES = {
    "BANANAS": "banana", "APPLES": "apple", "ORANGES": "orange",
    "STRAWBERRIES": "strawberry", "CUCUMBERS": "cucumber", "TOMATOES": "tomato",
    "LETTUCE": "lettuce", "LETTUCE (HEAD)": "lettuce", "LETTUCE (LEAF)": "lettuce",
    "GRAPES": "grape",
}
NUMBER = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")


def fingerprint(path, role):
    return {"role": role, "path": path.relative_to(ROOT).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "bytes": path.stat().st_size}


def read(relative):
    return pd.read_csv(ROOT / relative, dtype=str, keep_default_na=False)


def numeric(value):
    text = str(value).strip()
    return float(text) if NUMBER.fullmatch(text) and math.isfinite(float(text)) else None


def classify_site(value):
    """Use explicit crop bases; reject post-harvest and ornamental substring hits."""
    label = re.sub(r"\s+", " ", value.upper().strip())
    crop = next((CROP_BASES[base] for base in sorted(CROP_BASES, key=len, reverse=True)
                 if label == base or label.startswith(base + " (")), "")
    if not crop or any(token in label for token in ["ORNAMENTAL", "NONBEARING", "NON-BEARING"]):
        return crop, "outside_exact_food_crop_scope"
    if any(token in label for token in ["POSTHARVEST", "POST-HARVEST", "STORED", "STORAGE", "HARVESTED", "PACKING"]):
        return crop, "postharvest_excluded"
    if any(token in label for token in ["PREPLANT", "PRE-PLANT"]):
        return crop, "before_planting_excluded"
    if any(token in label for token in ["FOLIAR", "SOIL TREATMENT", "DORMANT", "SEED TREATMENT"]):
        return crop, "preharvest_candidate_label_review_required"
    return crop, "application_stage_unresolved"


def unique_cas_links(crosswalk):
    """Never expand a product-ingredient row into an arbitrary many-CAS join."""
    frame = crosswalk.copy()
    frame["valid"] = frame.validated_casrn.map(lambda x: eda.cas_normalize(x) or "")
    rows = []
    for pc, group in frame.groupby("pc_code", sort=True):
        candidates = sorted(set(group.valid) - {""})
        rows.append({"pc_code": pc, "casrn": candidates[0] if len(candidates) == 1 else "",
                     "cas_status": "unique_validated_cas" if len(candidates) == 1 else
                     "ambiguous_validated_cas" if candidates else "no_validated_cas",
                     "cas_candidates": ";".join(candidates)})
    return pd.DataFrame(rows)


def composition_quality(products, linked):
    """Keep every candidate product, including those with no ingredient export rows."""
    totals = linked.assign(
        numeric_percent=pd.to_numeric(linked.active_ingredient_percent, errors="coerce")
    ).groupby("registration_id").numeric_percent.sum(min_count=1)
    counts = linked.groupby("registration_id").agg(
        declared_ingredient_rows=("pc_code", "size"),
        unresolved_percentage_rows=("percentage_status", lambda x: int(x.ne("numeric").sum()))).reset_index()
    counts = products[["registration_id"]].merge(counts, on="registration_id", how="left", validate="one_to_one")
    for field in ["declared_ingredient_rows", "unresolved_percentage_rows"]:
        counts[field] = counts[field].fillna(0).astype(int)
    counts["sum_declared_active_percent"] = counts.registration_id.map(totals)
    counts["active_total_over_100"] = counts.sum_declared_active_percent.gt(100)
    counts["composition_status"] = np.select(
        [counts.declared_ingredient_rows.eq(0), counts.unresolved_percentage_rows.gt(0)],
        ["no_ingredient_export_rows_unknown", "partial_or_invalid_percentage"], default="declared_actives_only")
    counts["limits"] = "Active-only declarations; no rows is unknown, not no chemicals; coformulants unresolved."
    return counts


def coformulated_pairs(linked):
    """Count distinct registrations declaring each pair of PC codes, not farm co-use."""
    support = {}
    for _, group in linked.groupby("registration_id"):
        for pair in itertools.combinations(sorted(set(group.pc_code)), 2):
            support[pair] = support.get(pair, 0) + 1
    metadata = linked.drop_duplicates("pc_code").set_index("pc_code")
    rows = []
    for (a, b), count in sorted(support.items()):
        rows.append({"pc_code_a": a, "pc_code_b": b,
            "name_a": metadata.loc[a, "name"], "name_b": metadata.loc[b, "name"],
            "casrn_a": metadata.loc[a, "casrn"], "casrn_b": metadata.loc[b, "casrn"],
            "declaring_product_ids": count,
            "evidence_state": "co-declared active ingredients; no farm co-use, reaction, synergy or safety inferred"})
    return pd.DataFrame(rows, columns=["pc_code_a", "pc_code_b", "name_a", "name_b", "casrn_a",
        "casrn_b", "declaring_product_ids", "evidence_state"])


def parse_phreeqc(text):
    """Extract only aqueous-species and phase equations, with original line numbers."""
    section = ""
    phase = ""
    current = None
    rows = []
    headers = {"SOLUTION_MASTER_SPECIES", "SOLUTION_SPECIES", "PHASES", "EXCHANGE_MASTER_SPECIES",
               "EXCHANGE_SPECIES", "SURFACE_MASTER_SPECIES", "SURFACE_SPECIES", "RATES",
               "PITZER", "SIT", "END", "NAMED_EXPRESSIONS", "ISOTOPES", "CALCULATE_VALUES"}
    for line_number, original in enumerate(text.splitlines(), 1):
        line = original.split("#", 1)[0].strip()
        if not line:
            continue
        if line in headers:
            if current is not None:
                rows.append(current)
                current = None
            section = line
            phase = ""
            continue
        if section not in {"SOLUTION_SPECIES", "PHASES"}:
            continue
        if "=" in line:
            if current is not None:
                rows.append(current)
            current = {"section": section, "phase_name": phase if section == "PHASES" else "",
                       "equation": " ".join(line.split()), "source_line": line_number,
                       "log_k_25_declared": "", "delta_h_original": "", "analytical_original": "",
                       "other_options": ""}
        elif current is not None and re.match(r"^-?(?:log_k|logk)\s", line, re.I):
            current["log_k_25_declared"] = line.split()[1]
        elif current is not None and re.match(r"^-?delta_h\s", line, re.I):
            current["delta_h_original"] = line.split(None, 1)[1]
        elif current is not None and re.match(r"^-?(?:analytic\w*|a_e|ae)\s", line, re.I):
            current["analytical_original"] = line.split(None, 1)[1]
        elif section == "PHASES" and not original[:1].isspace() and not line.startswith("-"):
            phase = line
        elif current is not None:
            current["other_options"] += line + " | "
    if current is not None:
        rows.append(current)
    frame = pd.DataFrame(rows)
    if frame.empty:
        raise ValueError("No PHREEQC equations found in the selected blocks")
    if frame.source_line.duplicated().any():
        raise ValueError("Duplicate PHREEQC source lines")
    return frame


def effective_log_k(row, kelvin=298.15):
    """USGS analytical expression takes precedence; no model of activities is implied."""
    if not math.isfinite(kelvin) or kelvin <= 0:
        raise ValueError("Temperature must be a finite positive kelvin value")
    if "add_logk" in str(row.get("other_options", "")).lower():
        raise ValueError("Named/additional log-K expressions require a full PHREEQC solver")
    analytical = row.get("analytical_original", "")
    if analytical:
        coefficients = [numeric(x) for x in analytical.split()]
        if not 1 <= len(coefficients) <= 6 or any(x is None for x in coefficients):
            raise ValueError("Unsupported analytical expression")
        a = coefficients + [0.0] * (6 - len(coefficients))
        return a[0] + a[1]*kelvin + a[2]/kelvin + a[3]*math.log10(kelvin) + a[4]/kelvin**2 + a[5]*kelvin**2
    if kelvin != 298.15:
        raise ValueError("This extraction does not evaluate non-25C van't Hoff expressions")
    value = numeric(row["log_k_25_declared"])
    if value is None:
        raise ValueError("No explicit numeric log K")
    return value


def ammonia_fraction(ph, pka):
    values = np.asarray(ph, dtype=float)
    if not np.isfinite(values).all() or not math.isfinite(pka):
        raise ValueError("pH and pKa must be finite")
    return expit(math.log(10) * (values - pka))


def health_references(path, selected_cas):
    book = pd.ExcelFile(path)
    reference = pd.read_excel(book, sheet_name="REF_SUB", keep_default_na=False, dtype=str)
    substances = pd.read_excel(book, sheet_name="SUB", keep_default_na=False, dtype=str)
    tox = pd.read_excel(book, sheet_name="FLEX_SUM.ToxRefValues", keep_default_na=False, dtype=str)
    if not reference["Document UUID"].is_unique or not substances["Document UUID"].is_unique:
        raise ValueError("Nonunique health-reference entity IDs")
    def cas_for(row):
        options = {eda.cas_normalize(row.get(c, "")) for c in ["Inventory.CASNumber", "CAS number"]}
        options.discard(None)
        return next(iter(options)) if len(options) == 1 else ""
    reference["casrn"] = reference.apply(cas_for, axis=1)
    ref_cas = reference.set_index("Document UUID").casrn.to_dict()
    sub_ref = substances.set_index("Document UUID")["ReferenceSubstance.ReferenceSubstance"].to_dict()
    tox["reference_uuid"] = tox["Parent UUID"].map(sub_ref).fillna("")
    tox["casrn"] = tox.reference_uuid.map(ref_cas).fillna("")
    selected = tox[tox.casrn.isin(selected_cas)].copy()
    families = [
        ("ADI", "AcceptableDailyIntake", "Adi", "lowerValue"),
        ("ARfD", "AcuteReferenceDose", "Arfd", "lowerValue"),
        ("AOEL", "AcceptableOperatorExposureLevel", "Aoel", "Value"),
        ("AAOEL", "AcuteAcceptableOperatorExposureLevel", "Aaoel", "Value"),
    ]
    result = []
    for endpoint, family, member, field in families:
        base = "HumanHealthHazardCharacteristics." + family + "."
        prefix = base + member + "."
        if prefix + field not in selected:
            raise ValueError("Missing expected toxicology endpoint field")
        for _, row in selected.iterrows():
            value = row.get(prefix + field, "")
            upper = row.get(prefix + "upperValue", "")
            if not value and not upper:
                continue
            result.append({
                "casrn": row.casrn, "reference_uuid": row.reference_uuid,
                "substance_uuid": row["Parent UUID"], "source_document_uuid": row["Document UUID"],
                "endpoint": endpoint, "value_original": value, "value_numeric": numeric(value),
                "parse_status": "numeric" if numeric(value) is not None else "qualified_or_missing",
                "unit_original": row.get(prefix + "Unit", ""),
                "lower_qualifier": row.get(prefix + "lowerQualifier", ""),
                "upper_original": upper, "upper_qualifier": row.get(prefix + "upperQualifier", ""),
                "assessment_body": row.get(base + "AssessmentBody", ""),
                "critical_endpoint": row.get(base + "CriticalEndpoint", ""),
                "population": row.get(base + "Population", ""),
            })
    frame = pd.DataFrame(result)
    if frame.empty:
        raise ValueError("No selected endpoint records found; inspect identity/endpoint coverage")
    # Flattened repetitions are counted, never presented as independent experiments.
    keys = [c for c in frame if c != "value_numeric"]
    frame = frame.groupby(keys, dropna=False).size().reset_index(name="flattened_export_rows")
    frame["value_numeric"] = frame.value_original.map(numeric)
    return frame


def validate_curated(frames, assets):
    products = frames["products"]
    if not products.product_id.is_unique or not products.stage.eq("preharvest").all():
        raise ValueError("Curated product identity/stage mismatch")
    ids = set(products.product_id)
    for name in ["ingredients", "interactions", "hazards"]:
        if not (set(frames[name].product_id) - {""}).issubset(ids):
            raise ValueError("Unknown curated product foreign key: " + name)
    for name, column in [("products", "label_asset_id"), ("ingredients", "asset_id"),
                         ("hazards", "asset_id"), ("interactions", "asset_ids")]:
        requested = {asset for value in frames[name][column] for asset in value.split(";") if asset}
        if not requested.issubset(assets):
            raise ValueError("Unacquired supporting assets: " + name)
    for name, key in [("hazards", "hazard_id"), ("interactions", "interaction_id")]:
        if not frames[name][key].is_unique:
            raise ValueError("Duplicate curated finding identity")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    output = OUT / "sample" if args.sample else OUT
    output.mkdir(parents=True, exist_ok=True)
    validation_path = output / "validation.json"
    if validation_path.exists():
        validation_path.unlink()  # An interrupted rebuild must not retain an old passed status.
    snapshots = []
    def tracked(relative, role):
        path = ROOT / relative
        snapshots.append(fingerprint(path, role))
        return path
    for name, relative in {**INPUTS, **CURATED}.items():
        tracked(relative, name)
    for relative in ["EDA/scripts/preharvest_products.py", "EDA/scripts/eda.py", "downloads/acquire_preharvest.py", "downloads/acquire.py"]:
        tracked(relative, "analysis/acquisition code")
    manifest = read("research notes/acquisition/preharvest_source_manifest.csv")
    plan = read("research notes/acquisition/preharvest_source_plan.csv")
    tracked("research notes/acquisition/preharvest_source_manifest.csv", "new acquisition manifest")
    tracked("research notes/acquisition/preharvest_source_plan.csv", "expected asset inventory")
    tracked("research notes/acquisition/acquisition_manifest.csv", "original batch manifest unchanged")
    if not manifest.asset_id.is_unique or set(plan.asset_id) != set(manifest.asset_id):
        raise ValueError("Acquisition inventory does not reconcile")
    acquired = manifest[manifest.status.eq("acquired")]
    asset_paths = {}
    for row in acquired.itertuples(index=False):
        path = tracked(row.local_file, "acquired " + row.asset_id)
        if snapshots[-1]["sha256"] != row.sha256 or str(snapshots[-1]["bytes"]) != row.bytes:
            raise ValueError("Acquired source integrity mismatch: " + row.asset_id)
        asset_paths[row.asset_id] = path
    frames = {name: read(relative) for name, relative in CURATED.items()}
    validate_curated(frames, set(asset_paths))
    print("Analysing catalogues and chemical identity", flush=True)
    products = read(INPUTS["epa_products"])
    ingredients = read(INPUTS["epa_ingredients"])
    sites = read(INPUTS["epa_sites"])
    if not products.registration_id.is_unique:
        raise ValueError("Nonunique EPA product identity")
    sites["crop"], sites["stage_status"] = zip(*sites.source_site_name.map(classify_site))
    sites["source_row_number"] = np.arange(2, len(sites)+2)
    sites = sites[sites.registration_id.isin(products.registration_id)].copy()
    eligible = set(sites.loc[sites.stage_status.eq("preharvest_candidate_label_review_required"), "registration_id"])
    if args.sample:
        eligible = set(sorted(eligible)[:50])
        sites = sites[sites.registration_id.isin(eligible)].copy()
    scope_audit = sites.groupby(["crop", "stage_status"], dropna=False).agg(
        source_rows=("registration_id", "size"), product_ids=("registration_id", "nunique")).reset_index()
    selected_products = products[products.registration_id.isin(eligible)].copy()
    linked = ingredients[ingredients.registration_id.isin(eligible)].copy()
    initial_count = len(linked)
    linked = linked.merge(unique_cas_links(read(INPUTS["epa_cas"])), on="pc_code", how="left", validate="many_to_one").fillna("")
    linked.loc[linked.cas_status.eq(""), "cas_status"] = "pc_code_not_in_crosswalk"
    if len(linked) != initial_count:
        raise ValueError("Chemical join changed ingredient grain")
    chemical_summary = linked.groupby(["pc_code", "name", "casrn", "cas_status"], dropna=False).agg(
        product_ids=("registration_id", "nunique"), ingredient_rows=("registration_id", "size")).reset_index()
    percent = linked.active_ingredient_percent.map(numeric)
    linked["percentage_status"] = ["missing_or_unparsed" if v is None or pd.isna(v) else "outside_0_100" if not 0 <= v <= 100 else "numeric"
                                   for v in percent]
    counts = composition_quality(selected_products, linked)
    pairs = coformulated_pairs(linked)
    fertilisers = read(INPUTS["fertilisers"])
    components = read(INPUTS["fertiliser_components"])
    if not fertilisers.registration_id.is_unique or not set(components.registration_id).issubset(set(fertilisers.registration_id)):
        raise ValueError("Fertiliser product/component key mismatch")
    if args.sample:
        fertilisers = fertilisers.head(100)
        components = components[components.registration_id.isin(fertilisers.registration_id)].copy()
    component_summary = components.groupby(["component_label", "component_code"], dropna=False).agg(
        product_ids=("registration_id", "nunique"), rows=("registration_id", "size"),
        missing=("parse_status", lambda x: int(x.eq("missing_value").sum())),
        unparsed=("parse_status", lambda x: int(x.eq("unparsed").sum()))).reset_index()
    component_summary["identity_limit"] = "Nutrient/component declaration; no molecular salt or complete formulation inferred"
    print("Parsing acquired reaction equations and source-labelled conditions", flush=True)
    reactions = parse_phreeqc(asset_paths["PHREEQC_DAT"].read_text(encoding="utf-8-sig"))
    for interaction in frames["interactions"].itertuples(index=False):
        if interaction.equation_source == "PHREEQC_DAT":
            match = reactions.equation.eq(" ".join(interaction.equation.split()))
            if interaction.phase_name:
                match &= reactions.phase_name.eq(interaction.phase_name)
            if int(match.sum()) != 1:
                raise ValueError("Reaction source equation not uniquely found: " + interaction.interaction_id)
    ammonia = reactions[reactions.equation.eq("NH4+ = NH3 + H+")]
    if len(ammonia) != 1:
        raise ValueError("Ammonium dissociation not uniquely found")
    pka = -effective_log_k(ammonia.iloc[0].to_dict())
    ph = np.arange(4, 10.50001, .25)
    speciation = pd.DataFrame({"pH_scenario": ph, "ammonia_fraction_ideal": ammonia_fraction(ph, pka),
        "temperature_C": 25., "pKa_effective": pka,
        "evidence_state": "illustrative ideal-dilute calculation; not observed crop data",
        "limits": "No gas concentration, exposure, kinetics or harm threshold predicted"})
    print("Linking endpoint-specific health references by exact validated CAS", flush=True)
    health_path = tracked("data/raw/DB005/OFT3.0 export repository.xlsx", "original OpenFoodTox workbook")
    selected_cas = (set(chemical_summary.casrn) | set(frames["hazards"].casrn) | set(frames["ingredients"].casrn)) - {""}
    health = health_references(health_path, selected_cas)
    coverage = health.groupby("casrn").agg(reference_rows=("endpoint", "size"),
        endpoint_types=("endpoint", lambda x: ";".join(sorted(set(x))))).reset_index()
    chemical_summary = chemical_summary.merge(coverage, on="casrn", how="left", validate="many_to_one")
    chemical_summary["reference_rows"] = chemical_summary.reference_rows.fillna(0).astype(int)
    chemical_summary["endpoint_types"] = chemical_summary.endpoint_types.fillna("")
    chemical_summary["health_evidence_status"] = np.where(chemical_summary.reference_rows.gt(0),
        "endpoint_reference_available_not_a_risk_verdict", "no_linked_endpoint_reference_unknown")
    endpoint_coverage = health.groupby(["endpoint", "unit_original", "parse_status"], dropna=False).agg(
        reference_rows=("casrn", "size"), chemical_ids=("casrn", "nunique"),
        original_flattened_rows=("flattened_export_rows", "sum")).reset_index()
    outputs = {
        "source_review": frames["source_review"], "source_acquisition": manifest,
        "reviewed_products": frames["products"], "reviewed_ingredients": frames["ingredients"],
        "epa_site_scope_audit": scope_audit, "epa_classified_sites": sites,
        "epa_growth_candidate_products": selected_products, "epa_growth_candidate_ingredients": linked,
        "epa_ingredient_summary": chemical_summary, "epa_composition_quality": counts,
        "epa_coformulated_pairs": pairs,
        "fertiliser_component_summary": component_summary,
        "phreeqc_equations": reactions, "condition_specific_interactions": frames["interactions"],
        "reviewed_hazards": frames["hazards"], "health_reference_values": health,
        "health_endpoint_coverage": endpoint_coverage, "ammonium_ph_sensitivity": speciation,
        "mixture_endpoint_coverage": read(INPUTS["mixture_coverage"]),
    }
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(), "sample": args.sample,
        "assessment_window": "planting through harvest inclusive",
        "expected_new_assets": len(plan), "acquired_new_assets": len(acquired),
        "failed_or_unverified_assets": manifest.loc[~manifest.status.eq("acquired"), ["asset_id", "error"]].to_dict("records"),
        "epa_catalogue_products_total": len(products), "epa_growth_candidate_products": len(selected_products),
        "epa_candidate_ingredient_rows": len(linked), "epa_candidate_pc_codes": linked.pc_code.nunique(),
        "epa_unique_cas_ids": chemical_summary.loc[chemical_summary.casrn.ne(""), "casrn"].nunique(),
        "epa_pc_codes_with_health_references": chemical_summary.loc[chemical_summary.reference_rows.gt(0), "pc_code"].nunique(),
        "epa_unresolved_percentage_rows": int(linked.percentage_status.ne("numeric").sum()),
        "epa_active_totals_over_100": int(counts.active_total_over_100.sum()),
        "epa_products_without_ingredient_rows": int(counts.declared_ingredient_rows.eq(0).sum()),
        "epa_coformulated_pc_pairs": len(pairs),
        "fertiliser_products": len(fertilisers), "fertiliser_component_rows": len(components),
        "fertiliser_missing_values": int(components.parse_status.eq("missing_value").sum()),
        "reviewed_preharvest_products": len(frames["products"]), "reviewed_declarations": len(frames["ingredients"]),
        "phreeqc_equations": len(reactions), "phreeqc_sections": reactions.section.value_counts().to_dict(),
        "reviewed_interaction_records": len(frames["interactions"]), "reviewed_hazard_records": len(frames["hazards"]),
        "health_reference_rows_after_exact_deduplication": len(health), "effective_ammonium_pKa_25C": pka,
        "limitations": [
            "EPA crop-site selection is a candidate screen, not current legal authorisation or applicability to every crop.",
            "Fertiliser nutrient guarantees do not disclose a complete molecular formulation or coformulants.",
            "Reaction equilibrium, precipitation, crop injury, handling hazards and consumer risk remain separate endpoints.",
            "Unknown chemistry and missing health references do not mean safe.",
            "No application-to-harvest residue model, food dose, clinical prediction, universal risk score or model training.",
            "Washing and post-harvest factors excluded; wider mixture assays remain background method evidence.",
        ],
    }
    for name, frame in outputs.items():
        frame.to_csv(output / (name + ".csv"), index=False, encoding="utf-8-sig")
    figures = ROOT / "EDA/figures/preharvest" / ("sample" if args.sample else "full")
    figures.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(15, 6), layout="constrained",
                             gridspec_kw={"width_ratios": [1.25, 1]})
    top = chemical_summary.nlargest(10, "product_ids").sort_values("product_ids")
    labels = [str(row.pc_code) + " " + textwrap.shorten(row["name"], width=38, placeholder="...")
              for _, row in top.iterrows()]
    axes[0].barh(labels, top.product_ids)
    axes[0].tick_params(axis="y", labelsize=8)
    axes[0].set_title("Top active ingredients in growth candidates", fontsize=11)
    axes[0].set_xlabel("Products declaring active ingredient (not risk)")
    axes[1].plot(ph, speciation.ammonia_fraction_ideal)
    axes[1].set(xlabel="pH scenario; not measured exposure", ylabel="Ideal-dilute un-ionised NH3 fraction",
                title="Illustrative NH3 speciation at 25 C")
    fig.savefig(figures / "catalogue_and_speciation.png", dpi=160)
    plt.close(fig)
    workbook = ROOT / "EDA/workbooks" / ("preharvest_products_sample.xlsx" if args.sample else "preharvest_products.xlsx")
    workbook.parent.mkdir(parents=True, exist_ok=True)
    print("Writing review workbook (long tables explicitly previewed)", flush=True)
    with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
        index = []
        for position, (name, frame) in enumerate(outputs.items(), 1):
            sheet = str(position) + " " + name[:25]
            frame.head(2000).to_excel(writer, sheet_name=sheet, index=False)
            index.append({"sheet": sheet, "csv": (output/(name+".csv")).relative_to(ROOT).as_posix(),
                          "complete_csv_rows": len(frame), "workbook_preview_rows": min(len(frame), 2000)})
        pd.DataFrame(index).to_excel(writer, sheet_name="Read me", index=False)
        pd.DataFrame({"limitation": summary["limitations"]}).to_excel(writer, sheet_name="Limits", index=False)
    after = [fingerprint(ROOT / row["path"], row["role"]) for row in snapshots]
    if after != snapshots:
        raise ValueError("A source input changed during the EDA")
    pd.DataFrame(snapshots).to_csv(output / "input_manifest.csv", index=False, encoding="utf-8-sig")
    (output / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    validation = {"status": "passed", "sample": args.sample, "source_inputs_unchanged": True,
        "expected_assets_reconciled": True, "source_hashes_verified": True,
        "ingredient_join_grain_preserved": True, "curated_foreign_keys_valid": True,
        "curated_equations_match_acquired_database": True,
        "tables": {name: len(frame) for name, frame in outputs.items()},
        "workbook": workbook.relative_to(ROOT).as_posix(), "figure": (figures/"catalogue_and_speciation.png").relative_to(ROOT).as_posix()}
    validation_path.write_text(json.dumps(validation, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=True), flush=True)


if __name__ == "__main__":
    main()
