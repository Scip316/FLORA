"""Synthetic safety/contract checks, not new toxicology observations."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "EDA/scripts"))
sys.path.insert(0, str(ROOT / "downloads/sources"))
import notebook_support as support
import acquire_health_case as acquisition

case = support.load_module("malathion_case")


def source_fixture():
    description = {"aid": {"id": 1347397, "version": 1}, "results": [
        {"tid": 1, "name": "Potency-Replicate_1", "unit": 5},
        {"tid": 2, "name": "Activity at 0.017 uM-Replicate_1", "unit": 15,
         "tc": {"concentration": 0.0167264, "unit": 5}},
        {"tid": 3, "name": "Activity at 1.0 uM-Replicate_2", "type": 4}]}
    payload = {"PC_AssaySubmit": {"assay": {"descr": description}, "data": [
        {"sid": 42, "outcome": 1, "data": [
            {"tid": 2, "value": {"fval": 0.0}}, {"tid": 3, "value": {"sval": "-25.0"}}]}]}}
    descriptor = {"PC_AssayContainer": [{"assay": {"descr": copy.deepcopy(description)}}]}
    identity = {42: {"casrn": "1634-78-2", "name": "malaoxon", "cid": 15415}}
    return payload, descriptor, identity


def model_fixture():
    return {"contract_version": 1, "human_health_risk_model": False, "target": "assay inhibition",
            "limits": case.MODEL_LIMITS, "entries": [{
                "casrn": "1634-78-2", "aid": 1347397,
                "concentration_min_uM": 0.01, "concentration_max_uM": 10,
                "parameters": {"bottom": 0, "top": 100, "log10_ic50_uM": 0, "hill": 1},
                "system": "synthetic enzyme fixture", "microsomes": "absent",
                "protocol": "synthetic protocol", "source_sids": [41, 42]}]}


class MalathionCaseTests(unittest.TestCase):
    def test_rounded_labels_preserve_typed_concentration_and_real_zero(self):
        payload, descriptor, identities = source_fixture()
        points, potencies, unresolved, originals = case.parse_assay(1347397, payload, descriptor, identities)
        self.assertEqual(len(points), 1)
        self.assertEqual(points.iloc[0].concentration_uM, 0.0167264)
        self.assertEqual(points.iloc[0].activity_change_pct, 0)
        self.assertEqual(potencies.iloc[0].potency_status, "not_reported")
        self.assertTrue(case.pd.isna(potencies.iloc[0].potency_uM))
        self.assertEqual(len(unresolved), 1)
        self.assertEqual(json.loads(unresolved.iloc[0].value_original_json), {"sval": "-25.0"})
        self.assertEqual(json.loads(originals.iloc[0].source_record_json), payload["PC_AssaySubmit"]["data"][0])

    def test_real_concentration_conflict_fails_instead_of_guessing_units(self):
        payload, descriptor, identities = source_fixture()
        for description in [payload["PC_AssaySubmit"]["assay"]["descr"], descriptor["PC_AssayContainer"][0]["assay"]["descr"]]:
            description["results"][1]["tc"]["concentration"] = 17
        with self.assertRaisesRegex(ValueError, "concentration disagree"):
            case.parse_assay(1347397, payload, descriptor, identities)

    def test_exact_identity_and_descriptor_versions_are_required(self):
        payload, descriptor, identities = source_fixture()
        with self.assertRaisesRegex(ValueError, "Unresolved source substance"):
            case.parse_assay(1347397, payload, descriptor, {})
        descriptor["PC_AssayContainer"][0]["assay"]["descr"]["aid"]["version"] = 2
        with self.assertRaisesRegex(ValueError, "versions disagree"):
            case.parse_assay(1347397, payload, descriptor, identities)

    def test_repeated_source_result_is_not_silently_deduplicated(self):
        payload, descriptor, identities = source_fixture()
        payload["PC_AssaySubmit"]["data"][0]["data"].append({"tid": 2, "value": {"fval": 0}})
        with self.assertRaisesRegex(ValueError, "Repeated result"):
            case.parse_assay(1347397, payload, descriptor, identities)

    def test_string_nan_and_infinite_values_are_not_promoted_to_measurements(self):
        for value in [{"sval": "0"}, {"fval": float("nan")}, {"fval": float("inf")}, {}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                case.number(value)

    def test_molar_units_agree_without_a_food_or_body_dose_conversion(self):
        model = model_fixture()
        for concentration, unit in [(1, "uM"), (1000, "nM"), (1e-6, "M")]:
            result = case.predict_assay_response(model, "1634-78-2", 1347397, concentration, unit)
            self.assertEqual(result["status"], "assay_response_only")
            self.assertAlmostEqual(result["predicted_inhibition_pct"], 50)
            self.assertIsNone(result["human_risk_level"])
        self.assertEqual(case.predict_assay_response(model, "1634-78-2", 1347397, 1, "mg/kg")["status"], "unknown")

    def test_clinical_mixture_unknown_chemical_and_extrapolation_are_refused(self):
        model = model_fixture()
        for purpose in ["human_risk", "mixture"]:
            self.assertEqual(case.predict_assay_response(model, "1634-78-2", 1347397, 1, purpose=purpose)["status"], "unknown")
        for casrn, aid, concentration in [("121-75-5", 1347397, 1), ("1634-78-2", 1347399, 1), ("1634-78-2", 1347397, 11)]:
            self.assertEqual(case.predict_assay_response(model, casrn, aid, concentration)["status"], "unknown")

    def test_invalid_concentrations_and_model_contract_fail_explicitly(self):
        model = model_fixture()
        for value in [0, -1, True, None, "bad", float("nan"), float("inf")]:
            self.assertEqual(case.predict_assay_response(model, "1634-78-2", 1347397, value)["status"], "unknown")
        model["human_health_risk_model"] = True
        with self.assertRaisesRegex(ValueError, "model contract"):
            case.predict_assay_response(model, "1634-78-2", 1347397, 1)

    def test_whole_source_sids_are_held_out_and_flat_curves_are_unsupported(self):
        import numpy as np
        rows = []
        for sid, shift in [(1, 0), (2, 1)]:
            for x, y in zip(np.geomspace(0.001, 1000, 13), [0, 0, 1, 2, 7, 20, 50, 80, 93, 98, 99, 100, 100]):
                rows.append(dict(casrn="1634-78-2", aid=1347397, sid=sid, concentration_uM=x, inhibition_pct=y+shift))
        frame = case.pd.DataFrame(rows)
        contexts = case.pd.DataFrame([dict(aid=1347397, source_sha256="fixture", protocol_original="fixture", system="fixture", microsomes="absent")])
        model, folds, decisions = case.train_models(frame, contexts)
        self.assertEqual(len(model["entries"]), 1)
        self.assertEqual(len(folds), 2)
        for fold in folds.itertuples():
            self.assertNotIn(fold.heldout_sid, json.loads(fold.training_sids_json))
            self.assertEqual(fold.training_rows, 13)
            self.assertEqual(fold.heldout_rows, 13)
        frame["inhibition_pct"] = 0
        model, folds, decisions = case.train_models(frame, contexts)
        self.assertEqual(model["entries"], [])
        self.assertTrue(decisions.status.eq("unsupported").all())

    def test_changed_model_inputs_are_not_silently_used(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); source = root / "source.csv"; source.write_text("original")
            model = model_fixture()
            model["analysis_source_sha256"] = support.source_sha256(Path(case.__file__))
            model["source_fingerprints"] = [{"path": "source.csv", "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}]
            path = root / "model.json"; path.write_text(json.dumps(model))
            with patch.object(case, "ROOT", root):
                self.assertEqual(case.read_model(path)["contract_version"], 1)
                source.write_text("changed")
                with self.assertRaisesRegex(ValueError, "input changed"):
                    case.read_model(path)

    def test_acquisition_rejects_traversal_and_wrong_source_identity(self):
        row = {"source_id": "ACHE_1347397_DATA", "file_name": "../escape.json", "url": "https://example.com/source"}
        with self.assertRaisesRegex(ValueError, "basename"):
            acquisition.target_for(row)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "source.json"
            path.write_text(json.dumps({"PC_AssaySubmit": {"assay": {"descr": {"aid": {"id": 1}}}, "data": [{}]}}))
            row["file_name"] = path.name
            with self.assertRaisesRegex(ValueError, "ID mismatch"):
                acquisition.validate_case(path, row)

    def test_unmatched_existing_source_is_preserved_and_failure_is_isolated(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            target = root / "raw/ACHE_1347397_DATA/source.json"
            target.parent.mkdir(parents=True)
            target.write_text("immutable unrecognised source")
            before = target.read_bytes()
            row = {"source_id": "ACHE_1347397_DATA", "file_name": "source.json", "url": "https://example.com/source"}
            with patch.object(acquisition, "ROOT", root), patch.object(acquisition, "RAW", root / "raw"), patch.object(acquisition.shared, "RAW", root / "raw"):
                result = acquisition.acquire_checked(row, {})
            self.assertEqual(result["status"], "failed")
            self.assertIn("refusing overwrite", result["error"])
            self.assertEqual(target.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
