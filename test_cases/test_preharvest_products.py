"""Regression checks for the new research batch; fixtures are synthetic, not scientific data."""
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "EDA/scripts"))
sys.path.insert(0, str(ROOT / "downloads/sources"))
import preharvest_products as analysis
import acquire_preharvest as acquisition


class PreharvestAnalysisTests(unittest.TestCase):
    def test_scope_excludes_postharvest_ornamentals_and_substring_hits(self):
        self.assertEqual(analysis.classify_site("APPLES (POSTHARVEST APPLICATION TO PLANTS)")[1], "postharvest_excluded")
        self.assertEqual(analysis.classify_site("LETTUCE (HEAD) (GREENHOUSE-FOLIAR TREATMENT)"),
                         ("lettuce", "preharvest_candidate_label_review_required"))
        self.assertEqual(analysis.classify_site("APPLES (ORNAMENTAL) (NONBEARING)")[1], "outside_exact_food_crop_scope")
        self.assertEqual(analysis.classify_site("GRAPEFRUIT (FOLIAR TREATMENT)")[0], "")
        self.assertEqual(analysis.classify_site("TOMATOES")[1], "application_stage_unresolved")
        self.assertEqual(analysis.classify_site("TOMATOES (PREPLANT SOIL TREATMENT)")[1], "before_planting_excluded")

    def test_cas_ambiguity_is_not_resolved_arbitrarily(self):
        frame = pd.DataFrame({"pc_code": ["A", "A", "B", "B", "C"],
            "validated_casrn": ["7664-41-7", "1305-62-0", "7664-41-7", "7664-41-7", "7664-41-8"]})
        result = analysis.unique_cas_links(frame).set_index("pc_code")
        self.assertEqual(result.loc["A", "casrn"], "")
        self.assertEqual(result.loc["A", "cas_status"], "ambiguous_validated_cas")
        self.assertEqual(result.loc["B", "casrn"], "7664-41-7")
        self.assertEqual(result.loc["C", "cas_status"], "no_validated_cas")

    def test_parser_preserves_source_lines_and_stops_at_unselected_blocks(self):
        text = ("SOLUTION_SPECIES\nNH4+ = NH3 + H+\n log_k -9.252\n"
                " -analytic 0.6322 -0.001225 -2835.76\nPHASES\nGypsum\n"
                " CaSO4:2H2O = Ca+2 + SO4-2 + 2 H2O\n log_k -4.580\n"
                "SURFACE_SPECIES\nX = Y\n log_k 9\n")
        result = analysis.parse_phreeqc(text)
        self.assertEqual(len(result), 2)
        self.assertEqual(result.source_line.tolist(), [2, 7])
        self.assertEqual(result.iloc[1].phase_name, "Gypsum")
        self.assertAlmostEqual(analysis.effective_log_k(result.iloc[0].to_dict()), -9.244219394809662)
        self.assertAlmostEqual(analysis.effective_log_k(result.iloc[1].to_dict()), -4.58)

    def test_equilibrium_sensitivity_is_bounded_and_rejects_missing_inputs(self):
        result = analysis.ammonia_fraction(np.array([-300, 9.25, 300]), 9.25)
        self.assertTrue(np.isfinite(result).all())
        self.assertEqual(result[1], .5)
        self.assertLess(result[0], 1e-100)
        self.assertGreater(result[2], .999999)
        with self.assertRaises(ValueError):
            analysis.ammonia_fraction([float("nan")], 9.25)
        with self.assertRaises(ValueError):
            analysis.effective_log_k({"analytical_original": "", "log_k_25_declared": "-9.252"}, 300)

    def test_curated_stage_and_source_applicability_are_required(self):
        frames = {"products": pd.DataFrame([{"product_id": "P", "stage": "postharvest", "label_asset_id": "A"}]),
            "ingredients": pd.DataFrame(columns=["product_id", "asset_id"]),
            "hazards": pd.DataFrame(columns=["product_id", "asset_id", "hazard_id"]),
            "interactions": pd.DataFrame(columns=["product_id", "asset_ids", "interaction_id"])}
        with self.assertRaisesRegex(ValueError, "stage"):
            analysis.validate_curated(frames, {"A"})


    def test_products_with_no_composition_rows_remain_explicitly_unknown(self):
        products = pd.DataFrame({"registration_id": ["P", "Q"]})
        linked = pd.DataFrame({"registration_id": ["P"], "pc_code": ["A"],
            "active_ingredient_percent": [""], "percentage_status": ["missing_or_unparsed"]})
        result = analysis.composition_quality(products, linked).set_index("registration_id")
        self.assertEqual(set(result.index), {"P", "Q"})
        self.assertEqual(result.loc["Q", "composition_status"], "no_ingredient_export_rows_unknown")
        self.assertTrue(pd.isna(result.loc["Q", "sum_declared_active_percent"]))
        self.assertEqual(result.loc["P", "composition_status"], "partial_or_invalid_percentage")

    def test_coformulation_counts_products_without_inventing_cross_product_pairs(self):
        linked = pd.DataFrame({"registration_id": ["P", "P", "P", "Q", "R"],
            "pc_code": ["A", "A", "B", "A", "C"], "name": ["a", "a", "b", "a", "c"],
            "casrn": ["", "", "", "", ""]})
        result = analysis.coformulated_pairs(linked)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0].declaring_product_ids, 1)
        self.assertEqual((result.iloc[0].pc_code_a, result.iloc[0].pc_code_b), ("A", "B"))


class PreharvestAcquisitionTests(unittest.TestCase):
    def row(self):
        return {"asset_id": "TEST", "source_id": "TEST_SOURCE", "file_name": "reaction.dat",
            "url": "https://example.invalid/reaction.dat", "landing_url": "", "kind": "dat",
            "required_markers": "SOLUTION_SPECIES", "user_agent": ""}

    def test_paths_and_non_https_are_rejected_before_network(self):
        row = self.row()
        for field, value in [("asset_id", "../TEST"), ("file_name", "../reaction.dat"),
                              ("file_name", "a\\b.dat"), ("url", "http://example.invalid/data")]:
            bad = dict(row, **{field: value})
            with self.assertRaises(ValueError):
                acquisition.target_for(bad)

    def test_verified_publication_reuse_and_tamper_rejection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            response = io.BytesIO(b"SOLUTION_SPECIES\nNH4+ = NH3 + H+\n log_k -9.252\n")
            response.headers = {"Content-Type": "text/plain"}
            with patch.object(acquisition, "ROOT", root), patch.object(acquisition, "RAW", root/"data/raw/preharvest"), \
                 patch.object(acquisition.shared, "RAW", root/"data/raw"), \
                 patch.object(acquisition.urllib.request, "urlopen", return_value=response) as network:
                row = self.row()
                first = acquisition.acquire_one(row, {})
                self.assertEqual(first["status"], "acquired")
                second = acquisition.acquire_one(row, {"TEST": first})
                self.assertEqual(second, first)
                self.assertEqual(network.call_count, 1)
                target = root / first["local_file"]
                target.write_bytes(b"SOLUTION_SPECIES\nmodified\n")
                failed = acquisition.acquire_one(row, {"TEST": first})
                self.assertEqual(failed["status"], "failed")
                self.assertIn("refusing overwrite", failed["error"])
                self.assertEqual(target.read_bytes(), b"SOLUTION_SPECIES\nmodified\n")

    def test_invalid_response_never_publishes_a_final_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            response = io.BytesIO(b"<html>download error</html>")
            response.headers = {"Content-Type": "text/html"}
            with patch.object(acquisition, "ROOT", root), patch.object(acquisition, "RAW", root/"data/raw/preharvest"), \
                 patch.object(acquisition.shared, "RAW", root/"data/raw"), \
                 patch.object(acquisition.urllib.request, "urlopen", return_value=response):
                result = acquisition.acquire_one(self.row(), {})
                self.assertEqual(result["status"], "failed")
                self.assertFalse((root/"data/raw/preharvest/TEST/reaction.dat").exists())
                self.assertEqual(list((root/"data/raw/preharvest").glob(".staging_*")), [])


if __name__ == "__main__":
    unittest.main()
