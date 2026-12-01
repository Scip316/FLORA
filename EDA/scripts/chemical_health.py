"""Audit exact-identity health evidence for the existing bounded chemical targets.

Counts describe source coverage, not independent experiments or human risk.
Original export rows, units, qualifiers and unresolved links are retained.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE

import chemistry_formulas as formulas

ROOT = formulas.ROOT
SOURCE_URL = "https://zenodo.org/records/19388272"
CONTEXT = {
    "endpoint": ["AdministrativeData.Endpoint"],
    "study_result_type": ["AdministrativeData.StudyResultType"],
    "reliability": ["AdministrativeData.Reliability", "AdministrativeData.Reliability.Other"],
    "route": ["MaterialsAndMethods.AdministrationExposure.RouteOfAdministration",
              "MaterialsAndMethods.AdministrationExposure.RouteOfAdministration.Other"],
    "species": ["MaterialsAndMethods.TestAnimals.Species", "MaterialsAndMethods.TestAnimals.Species.Other"],
    "population": ["MaterialsAndMethods.Method.TypeOfPopulation"],
    "duration": ["MaterialsAndMethods.AdministrationExposure." + name for name in [
        "DurationAndFrequencyOfTreatmentExposure", "DurationOfExposure.lowerValue",
        "DurationOfTest", "DurationOfTreatmentExposure"]],
    "frequency": ["MaterialsAndMethods.AdministrationExposure.FrequencyOfTreatment"],
    "administered_dose": ["MaterialsAndMethods.AdministrationExposure.DosesConcentrations.DoseConc.Value"],
    "administered_dose_unit": ["MaterialsAndMethods.AdministrationExposure.DosesConcentrations.DoseConc.Unit",
                               "MaterialsAndMethods.AdministrationExposure.DosesConcentrations.DoseConc.Unit.Other"],
    "effect_value": [],
    "effect_unit": [],
    "citation_pointer": ["DataSource.Reference"],
}
FAMILIES = [
    ("ADI", "AcceptableDailyIntake", "Adi"),
    ("ARfD", "AcuteReferenceDose", "Arfd"),
    ("AOEL", "AcceptableOperatorExposureLevel", "Aoel"),
    ("AAOEL", "AcuteAcceptableOperatorExposureLevel", "Aaoel"),
    ("Other", "OtherReferenceValues", "RefValue"),
]


def packed(values):
    return json.dumps(sorted(set(values) - {""}), ensure_ascii=False)


def fingerprint(path):
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def link_cas(frame, substances, reference):
    """Join only unique source entities, never names or nearest chemical forms."""
    if not reference["Document UUID"].is_unique or not substances["Document UUID"].is_unique:
        raise ValueError("Nonunique source entity IDs")
    ref_cas = reference.set_index("Document UUID").apply(formulas.exact_cas, axis=1)
    sub_cas = substances["ReferenceSubstance.ReferenceSubstance"].map(ref_cas).fillna("")
    mapping = dict(zip(substances["Document UUID"], sub_cas))
    result = frame.copy()
    result["casrn"] = result["Parent UUID"].map(mapping).fillna("")
    result["source_excel_row"] = range(2, len(result) + 2)
    return result


def document_view(studies):
    """One chemical/document entity, with distinct lexical values as JSON sets."""
    rows = []
    for (casrn, uuid), group in studies.groupby(["casrn", "Document UUID"], sort=False):
        record = {"casrn": casrn, "document_uuid": uuid, "flattened_export_rows": len(group),
                  "source_rows_json": json.dumps(group.source_excel_row.tolist())}
        for field, columns in CONTEXT.items():
            available = [c for c in columns if c in group]
            values = [v for c in available for v in group[c] if v != ""]
            record[field + "_values_json"] = packed(values)
            record["has_" + field] = bool(values)
        record["endpoint_conflict_review"] = len(json.loads(record["endpoint_values_json"])) > 1
        record["context_presence_is_not_pairing"] = True
        rows.append(record)
    columns = ["casrn", "document_uuid", "flattened_export_rows", "source_rows_json"]
    for field in CONTEXT:
        columns += [field + "_values_json", "has_" + field]
    columns += ["endpoint_conflict_review", "context_presence_is_not_pairing"]
    return pd.DataFrame(rows, columns=columns)


def reference_scope(population, population_other):
    if population_other or population not in {"adults", "consumers", "workers"}:
        return "population_unresolved_or_other_review"
    return "operator_reference" if population == "workers" else "consumer_reference"


def reference_view(frame):
    """Project each family's fields before deduplication of flattened repeats."""
    records = []
    for kind, family, member in FAMILIES:
        base = "HumanHealthHazardCharacteristics." + family + "."
        columns = [c for c in frame if c.startswith(base)]
        if not columns:
            raise ValueError("Missing reference family: " + family)
        identity = ["casrn", "Document UUID", "Parent UUID"]
        for keys, group in frame.groupby(identity + columns, sort=False, dropna=False):
            original = group.iloc[0]
            values = {c: original[c] for c in columns}
            if not any(values.values()):
                continue
            value_base = base + member + "."
            lower = original.get(value_base + "lowerValue", original.get(value_base + "Value", ""))
            upper = original.get(value_base + "upperValue", "")
            not_allocated = original.get(base + "NoAllocated", "")
            state = "value_reported" if lower or upper else "no_numeric_value_reported"
            if not_allocated.lower() == "true":
                state = "allocation_conflict_review" if lower or upper else "explicitly_not_allocated"
            population = original.get(base + "Population", "")
            other = original.get(base + "Population.Other", "")
            record = {
                "casrn": original.casrn, "document_uuid": original["Document UUID"],
                "substance_uuid": original["Parent UUID"], "reference_family": kind,
                "value_original": lower, "upper_value_original": upper,
                "lower_qualifier": original.get(value_base + "lowerQualifier", ""),
                "upper_qualifier": original.get(value_base + "upperQualifier", ""),
                "unit_original": original.get(value_base + "Unit", ""),
                "unit_other_original": original.get(value_base + "Unit.Other", ""),
                "descriptor_original": original.get(base + "ReferenceValueDescriptor", kind),
                "descriptor_other_original": original.get(base + "ReferenceValueDescriptor.Other", ""),
                "population_original": population, "population_other_original": other,
                "population_scope": reference_scope(population, other),
                "assessment_body_original": original.get(base + "AssessmentBody", ""),
                "assessment_body_other_original": original.get(base + "AssessmentBody.Other", ""),
                "critical_endpoint_pointer": original.get(base + "CriticalEndpoint", ""),
                "allocation_status": state, "no_allocated_original": not_allocated,
                "family_fields_original_json": json.dumps(values, ensure_ascii=False, sort_keys=True),
                "source_rows_json": json.dumps(group.source_excel_row.tolist()),
                "flattened_export_rows": len(group),
            }
            key = [record[c] for c in ["casrn", "document_uuid", "reference_family", "family_fields_original_json"]]
            record["reference_record_id"] = "HR_" + hashlib.sha256(json.dumps(key).encode()).hexdigest()[:24]
            records.append(record)
    result = pd.DataFrame(records)
    if result.empty:
        raise ValueError("No reference family records in the selected targets")
    if not result.reference_record_id.is_unique:
        raise ValueError("Duplicate projected reference identity")
    return result


def critical_links(references, all_studies):
    rows = []
    docs = {key: group for key, group in all_studies.groupby("Document UUID", sort=False)}
    for row in references.itertuples(index=False):
        pointer = row.critical_endpoint_pointer
        selected = docs.get(pointer)
        linked_cas = set(selected.casrn) - {""} if selected is not None else set()
        if not pointer:
            status = "no_pointer_reported"
        elif selected is None:
            status = "not_in_HumanHealth_sheet_review"
        elif linked_cas == {row.casrn}:
            status = "resolved_same_CAS_document"
        else:
            status = "resolved_document_identity_requires_review"
        rows.append({"reference_record_id": row.reference_record_id, "casrn": row.casrn,
                     "critical_endpoint_pointer": pointer, "link_status": status,
                     "linked_CAS_values_json": packed(linked_cas),
                     "linked_endpoint_values_json": packed(selected["AdministrativeData.Endpoint"]) if selected is not None else "[]"})
    return pd.DataFrame(rows)


def coverage_view(targets, reference, studies, values):
    records = []
    reference_cas = reference.apply(formulas.exact_cas, axis=1)
    for row in targets.itertuples(index=False):
        docs = studies[studies.casrn.eq(row.casrn)]
        refs = values[values.casrn.eq(row.casrn)]
        count = int(reference_cas.eq(row.casrn).sum())
        records.append({"name": row.name, "casrn": row.casrn, "target_scope": row.scope,
                        "exact_CAS_reference_entities": count, "study_documents": len(docs),
                        "reference_family_records": len(refs),
                        "value_bearing_reference_records": int(refs.allocation_status.eq("value_reported").sum()),
                        "study_coverage_status": "source_documents_present" if len(docs) else "no_exact_CAS_study_match_unknown",
                        "identity_status": "exact_CAS_reference_present" if count else "no_exact_CAS_reference_unknown"})
    return pd.DataFrame(records)


def preview(frame):
    changes = 0
    def clean(value):
        nonlocal changes
        if not isinstance(value, str):
            return value
        result = ILLEGAL_CHARACTERS_RE.sub("", value)[:30000]
        if result.startswith(("=", "+", "-", "@")):
            result = "'" + result
        changes += result != value
        return result
    return frame.head(2000).map(clean), changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true", help="First three existing chemical targets; separate outputs")
    args = parser.parse_args()
    output = ROOT / "EDA/tables/chemical_health"
    if args.sample:
        output /= "sample"
    output.mkdir(parents=True, exist_ok=True)
    validation = output / "validation.json"
    validation.unlink(missing_ok=True)
    acquisition = ROOT / "research notes/acquisition/acquisition_manifest.csv"
    manifest = pd.read_csv(acquisition, dtype=str, keep_default_na=False)
    pinned = manifest[(manifest.source_id == "DB005") & (manifest.file_name == formulas.WORKBOOK.name) & (manifest.status == "acquired")]
    if len(pinned) != 1 or pinned.iloc[0].sha256 != fingerprint(formulas.WORKBOOK)["sha256"]:
        raise ValueError("Original OpenFoodTox workbook does not match acquired source hash")
    paths = [formulas.WORKBOOK, acquisition, formulas.TARGETS, Path(__file__).resolve(),
             Path(formulas.__file__).resolve(), ROOT / "EDA/scripts/eda.py",
             ROOT / "research notes/notes/health_endpoint_reviews.csv"]
    before = [fingerprint(path) for path in paths]
    targets = pd.read_csv(formulas.TARGETS, dtype=str, keep_default_na=False)
    if not targets.casrn.is_unique or targets.casrn.map(formulas.eda.cas_normalize).isna().any():
        raise ValueError("Duplicate or invalid target CAS")
    if args.sample:
        targets = targets.head(3).copy()
    print("Reading original identity, substance, health-study and reference-value sheets", flush=True)
    with pd.ExcelFile(formulas.WORKBOOK) as book:
        reference = pd.read_excel(book, sheet_name="REF_SUB", dtype=str, keep_default_na=False)
        substances = pd.read_excel(book, sheet_name="SUB", dtype=str, keep_default_na=False)
        studies_original = pd.read_excel(book, sheet_name="END_STUDY_REC.HumanHealth", dtype=str, keep_default_na=False)
        values_original = pd.read_excel(book, sheet_name="FLEX_SUM.ToxRefValues", dtype=str, keep_default_na=False)
        literature = pd.read_excel(book, sheet_name="LIT", dtype=str, keep_default_na=False)
    if studies_original["Document UUID"].eq("").any():
        raise ValueError("Missing study document ID")
    for field, suffix in [("effect_value", (".lowerValue", ".upperValue")), ("effect_unit", (".Unit", ".Unit.Other"))]:
        CONTEXT[field] = [c for c in studies_original if c.startswith("ResultsAndDiscussion.") and ".EffectLevel." in c and c.endswith(suffix)]
    all_studies = link_cas(studies_original, substances, reference)
    all_values = link_cas(values_original, substances, reference)
    reviews = pd.read_csv(paths[-1], dtype=str, keep_default_na=False)
    if not reviews.review_id.is_unique or reviews.casrn.map(formulas.eda.cas_normalize).isna().any():
        raise ValueError("Duplicate review IDs or invalid review CAS")
    all_targets = pd.read_csv(formulas.TARGETS, dtype=str, keep_default_na=False)
    if not set(reviews.casrn).issubset(set(all_targets.casrn)):
        raise ValueError("Reviewed chemical outside the bounded inventory")
    for row in reviews[reviews.study_document_uuid.ne("")].itertuples(index=False):
        match = all_studies[all_studies["Document UUID"].eq(row.study_document_uuid)]
        if match.empty or set(match.casrn) != {row.casrn}:
            raise ValueError("Reviewed endpoint study identity mismatch")
    reviews = reviews[reviews.casrn.isin(targets.casrn)].copy()
    studies = all_studies[all_studies.casrn.isin(targets.casrn)].copy()
    raw_values = all_values[all_values.casrn.isin(targets.casrn)].copy()
    # Every retained scientific column must still be exactly the source row value.
    pd.testing.assert_frame_equal(studies[studies_original.columns], studies_original.loc[studies.index])
    pd.testing.assert_frame_equal(raw_values[values_original.columns], values_original.loc[raw_values.index])
    documents = document_view(studies)
    references = reference_view(raw_values)
    links = critical_links(references, all_studies)
    linked_rows = all_studies[all_studies["Document UUID"].isin(set(references.critical_endpoint_pointer) - {""})].copy()
    pointers = set()
    for frame, column in [(studies, "DataSource.Reference"), (linked_rows, "DataSource.Reference")]:
        for value in frame[column]:
            pointers.update(re.findall(r"[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}", value))
    citations = literature[literature["Document UUID"].isin(pointers)].copy()
    coverage = coverage_view(targets, reference, documents, references)
    fields = pd.DataFrame([{"field": field, "documents_with_field": int(documents["has_" + field].sum()),
                           "total_document_entities": len(documents), "presence_does_not_validate_pairing_or_applicability": True}
                          for field in CONTEXT])
    endpoints = documents[["casrn", "document_uuid", "endpoint_values_json"]].copy()
    endpoints["endpoint_original"] = endpoints.endpoint_values_json.map(json.loads)
    endpoints = endpoints.explode("endpoint_original").fillna("")
    endpoint_counts = endpoints.groupby(["casrn", "endpoint_original"], dropna=False).document_uuid.nunique().reset_index(name="document_entities")
    tables = {"chemical_coverage": coverage, "study_source_rows": studies, "study_documents": documents,
              "reference_source_rows": raw_values, "reference_values": references,
              "critical_endpoint_links": links, "referenced_study_source_rows": linked_rows,
              "literature_source_rows": citations, "field_coverage": fields, "endpoint_coverage": endpoint_counts,
              "reviewed_endpoints": reviews}
    for name, frame in tables.items():
        frame.to_csv(output / (name + ".csv"), index=False, encoding="utf-8-sig")
    workbook = ROOT / "EDA/workbooks" / ("chemical_health_sample.xlsx" if args.sample else "chemical_health.xlsx")
    workbook.parent.mkdir(parents=True, exist_ok=True)
    index = []
    with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
        for number, (name, frame) in enumerate(tables.items(), 1):
            sheet = str(number) + " " + name[:25]
            shown, changed = preview(frame)
            shown.to_excel(writer, sheet_name=sheet, index=False)
            index.append({"sheet": sheet, "csv": (output / (name + ".csv")).relative_to(ROOT).as_posix(),
                          "full_CSV_rows": len(frame), "preview_rows": len(shown), "preview_only_altered_cells": changed})
        pd.DataFrame(index).to_excel(writer, sheet_name="Read me", index=False)
    figure = ROOT / "EDA/figures/chemical_health" / ("sample" if args.sample else "full") / "evidence_coverage.png"
    figure.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(13, 7))
    axes[0].barh(coverage.name, coverage.study_documents)
    axes[0].set_xlabel("Source document entities (not independent experiments)")
    axes[0].set_title("Exact-CAS health-study coverage")
    axes[1].barh(fields.field, fields.documents_with_field)
    axes[1].set_xlabel("Documents with any reported field value")
    axes[1].set_title("Context coverage; presence is not completeness")
    fig.tight_layout(); fig.savefig(figure, dpi=160); plt.close(fig)
    summary = {"sample": args.sample, "target_chemicals": len(targets),
               "targets_with_exact_CAS_reference": int(coverage.exact_CAS_reference_entities.gt(0).sum()),
               "targets_with_health_study_documents": int(coverage.study_documents.gt(0).sum()),
               "targets_with_reference_records": int(coverage.reference_family_records.gt(0).sum()),
               "selected_flattened_study_rows": len(studies), "selected_study_document_entities": len(documents),
               "selected_reference_export_rows": len(raw_values), "projected_reference_records": len(references),
               "reviewed_endpoint_records": len(reviews),
               "reference_families": references.reference_family.value_counts().to_dict(),
               "allocation_states": references.allocation_status.value_counts().to_dict(),
               "critical_link_states": links.link_status.value_counts().to_dict(),
               "literature_pointer_UUIDs": len(pointers), "resolved_literature_entities": citations["Document UUID"].nunique(),
               "all_source_study_rows": len(all_studies), "all_study_rows_without_exact_CAS": int(all_studies.casrn.eq("").sum()),
               "source_url": SOURCE_URL,
               "limits": ["Coverage EDA, not causal chemical-to-health correlation or risk prediction.",
                          "HumanHealth is a hazard domain; many source studies are nonhuman.",
                          "Reference records include operator, consumer, other/animal and unresolved contexts; do not pool them.",
                          "Different descriptors, units, qualifiers and assessment histories are not averaged.",
                          "Document UUIDs are source entities, not independently verified experiments.",
                          "Exact CAS matches exclude other salts/species and unresolved group identities.",
                          "Field presence across a document does not prove a paired or complete dose-response observation.",
                          "The raw-source CSVs preserve all original lexical fields; workbook previews can shorten or escape cells.",
                          "Original EFSA scientific outputs require review before interpreting health consequences."]}
    if before != [fingerprint(path) for path in paths]:
        raise ValueError("Source input changed during health EDA")
    pd.DataFrame(before).to_csv(output / "input_manifest.csv", index=False, encoding="utf-8-sig")
    (output / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    validation.write_text(json.dumps({"status": "passed", "sample": args.sample,
        "source_inputs_unchanged": True, "workbook_matches_acquisition_manifest": True,
        "original_selected_fields_preserved": True, "target_inventory_reconciled": set(coverage.casrn) == set(targets.casrn),
        "tables": {name: len(frame) for name, frame in tables.items()},
        "workbook": workbook.relative_to(ROOT).as_posix(), "figure": figure.relative_to(ROOT).as_posix()}, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
