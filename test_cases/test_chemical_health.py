"""Synthetic regression checks for identity, evidence grain and missingness."""
import json
from pathlib import Path
import sys
import unittest

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "EDA/scripts"))
import chemical_health as health
import chemistry_formulas as formulas


def reference_fixture(**changes):
    row = {"casrn": "121-75-5", "Document UUID": "REF1", "Parent UUID": "SUB1", "source_excel_row": 2}
    for _, family, _ in health.FAMILIES:
        row["HumanHealthHazardCharacteristics." + family + ".NoAllocated"] = ""
    base = "HumanHealthHazardCharacteristics.AcceptableDailyIntake."
    row.update({base + "Adi.lowerValue": "0.03", base + "Adi.Unit": "mg/kg bw/day",
                base + "Population": "consumers", base + "CriticalEndpoint": "STUDY1"})
    row.update(changes)
    return row


class ChemicalHealthTests(unittest.TestCase):
    def test_conflicting_CAS_fields_are_unresolved(self):
        self.assertEqual(formulas.exact_cas({"Inventory.CASNumber": "121-75-5", "CAS number": "1634-78-2"}), "")
        self.assertEqual(formulas.exact_cas({"Inventory.CASNumber": "121-75-6", "CAS number": "121-75-5"}), "121-75-5")
        self.assertEqual(formulas.crosscheck_status(False, "X", ["X"]), "CAS_synonym_unconfirmed")

    def test_identity_join_keeps_unknown_parent_and_conflicting_reference(self):
        ref = pd.DataFrame({"Document UUID": ["R1", "R2"], "Inventory.CASNumber": ["121-75-5", "121-75-5"], "CAS number": ["", "1634-78-2"]})
        sub = pd.DataFrame({"Document UUID": ["S1", "S2"], "ReferenceSubstance.ReferenceSubstance": ["R1", "R2"]})
        source = pd.DataFrame({"Parent UUID": ["S1", "S2", "missing"], "value": ["<0.1", "", "0"]})
        result = health.link_cas(source, sub, ref)
        self.assertEqual(result.casrn.tolist(), ["121-75-5", "", ""])
        self.assertEqual(result.value.tolist(), ["<0.1", "", "0"])
        self.assertEqual(result.source_excel_row.tolist(), [2, 3, 4])

    def test_nonunique_source_entities_fail(self):
        ref = pd.DataFrame({"Document UUID": ["R", "R"]})
        sub = pd.DataFrame({"Document UUID": ["S"]})
        with self.assertRaisesRegex(ValueError, "Nonunique"):
            health.link_cas(pd.DataFrame(), sub, ref)

    def test_flattened_rows_do_not_become_independent_documents(self):
        source = pd.DataFrame({"casrn": ["121-75-5"] * 2, "Document UUID": ["S"] * 2,
            "source_excel_row": [2, 3], "AdministrativeData.Endpoint": ["acute toxicity: oral"] * 2,
            "MaterialsAndMethods.TestAnimals.Species": ["rat", "rat"]})
        result = health.document_view(source)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0].flattened_export_rows, 2)
        self.assertFalse(result.iloc[0].has_route)
        self.assertEqual(json.loads(result.iloc[0].species_values_json), ["rat"])

    def test_reference_projection_removes_only_family_repetition(self):
        base = "HumanHealthHazardCharacteristics.AcuteReferenceDose."
        a = reference_fixture(**{base + "Arfd.lowerValue": "0.1"})
        b = reference_fixture(**{base + "Arfd.lowerValue": "0.2", "source_excel_row": 3})
        result = health.reference_view(pd.DataFrame([a, b]))
        adi = result[result.reference_family.eq("ADI")]
        acute = result[result.reference_family.eq("ARfD")]
        self.assertEqual(len(adi), 1)
        self.assertEqual(adi.iloc[0].flattened_export_rows, 2)
        self.assertEqual(set(acute.value_original), {"0.1", "0.2"})
        self.assertTrue(result.reference_record_id.is_unique)

    def test_nonallocated_and_conflicting_values_are_retained(self):
        base = "HumanHealthHazardCharacteristics.AcceptableDailyIntake."
        blank = reference_fixture(**{base + "Adi.lowerValue": "", base + "NoAllocated": "True"})
        conflict = reference_fixture(**{base + "NoAllocated": "True", "Document UUID": "REF2"})
        result = health.reference_view(pd.DataFrame([blank, conflict]))
        self.assertEqual(set(result.allocation_status), {"explicitly_not_allocated", "allocation_conflict_review"})
        self.assertIn("", set(result.value_original))

    def test_units_qualifiers_and_operator_context_are_not_pooled(self):
        base = "HumanHealthHazardCharacteristics.AcceptableOperatorExposureLevel."
        other = "HumanHealthHazardCharacteristics.OtherReferenceValues."
        row = reference_fixture(**{base + "Aoel.Value": "0.03", base + "Aoel.Unit": "mg/kg bw/day",
            base + "Population": "workers", other + "RefValue.lowerValue": "10000",
            other + "RefValue.lowerQualifier": ">", other + "RefValue.Unit": "other:",
            other + "RefValue.Unit.Other": "dimensionless", other + "ReferenceValueDescriptor.Other": "MOE"})
        result = health.reference_view(pd.DataFrame([row])).set_index("reference_family")
        self.assertEqual(result.loc["AOEL", "population_scope"], "operator_reference")
        self.assertEqual(result.loc["Other", "lower_qualifier"], ">")
        self.assertEqual(result.loc["Other", "unit_other_original"], "dimensionless")
        self.assertEqual(result.loc["Other", "descriptor_other_original"], "MOE")
        self.assertEqual(health.reference_scope("sheep", ""), "population_unresolved_or_other_review")

    def test_critical_endpoint_is_a_pointer_with_identity_checks(self):
        values = health.reference_view(pd.DataFrame([reference_fixture()]))
        studies = pd.DataFrame({"Document UUID": ["STUDY1"], "casrn": ["1634-78-2"], "AdministrativeData.Endpoint": ["repeated dose"]})
        result = health.critical_links(values, studies)
        self.assertEqual(result.iloc[0].link_status, "resolved_document_identity_requires_review")
        self.assertEqual(json.loads(result.iloc[0].linked_CAS_values_json), ["1634-78-2"])

    def test_missing_health_coverage_retains_target_as_unknown(self):
        targets = pd.DataFrame({"name": ["malathion", "nitrite"], "casrn": ["121-75-5", "14797-65-0"], "scope": ["parent", "nitrogen"]})
        reference = pd.DataFrame({"Inventory.CASNumber": ["121-75-5"], "CAS number": [""]})
        documents = pd.DataFrame({"casrn": ["121-75-5"]})
        values = health.reference_view(pd.DataFrame([reference_fixture()]))
        result = health.coverage_view(targets, reference, documents, values).set_index("casrn")
        self.assertEqual(len(result), 2)
        self.assertEqual(result.loc["14797-65-0", "study_documents"], 0)
        self.assertEqual(result.loc["14797-65-0", "study_coverage_status"], "no_exact_CAS_study_match_unknown")

    def test_excel_preview_does_not_mutate_complete_source(self):
        original = pd.DataFrame({"text": ["=1+1", "a\x01b", "x" * 31000]})
        result, count = health.preview(original)
        self.assertEqual(count, 3)
        self.assertEqual(result.iloc[0, 0], "'=1+1")
        self.assertEqual(result.iloc[1, 0], "ab")
        self.assertEqual(len(result.iloc[2, 0]), 30000)
        self.assertEqual(original.iloc[1, 0], "a\x01b")
        self.assertEqual(len(original.iloc[2, 0]), 31000)


if __name__ == "__main__":
    unittest.main()
