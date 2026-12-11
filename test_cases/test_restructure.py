"""Layout, consolidation and master-acquisition regression checks."""
import csv
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "EDA/scripts"))
from notebook_support import load_module

shared = load_module("shared_datasets")
spec = importlib.util.spec_from_file_location("flora_download", ROOT / "downloads/download.py")
download = importlib.util.module_from_spec(spec)
spec.loader.exec_module(download)


def write(path, fields, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


class ConsolidationTests(unittest.TestCase):
    def test_duplicate_product_copies_keep_one_row_and_all_lineage(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a.csv", Path(temp) / "b.csv"
            rows = [{"product_id": "p1", "value": "<0.1", "unknown": ""}]
            write(a, ["product_id", "value", "unknown"], rows)
            write(b, ["unknown", "value", "product_id"], rows)
            fields, result, lineage, conflicts = shared.combine_rows([a, b], ["product_id"])
            self.assertEqual(result, rows)
            self.assertEqual(fields, ["product_id", "value", "unknown"])
            self.assertEqual(len(lineage), 2)
            self.assertEqual([r["source_row"] for r in lineage], [2, 2])
            self.assertFalse(conflicts)

    def test_conflicting_same_product_values_are_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a.csv", Path(temp) / "b.csv"
            write(a, ["product_id", "value"], [{"product_id": "p", "value": "0"}])
            write(b, ["product_id", "value"], [{"product_id": "p", "value": ""}])
            _, rows, _, conflicts = shared.combine_rows([a, b], ["product_id"])
            self.assertEqual([r["value"] for r in rows], ["0", ""])
            self.assertEqual(len(conflicts), 1)

    def test_different_schemas_and_empty_keys_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a.csv", Path(temp) / "b.csv"
            write(a, ["product_id"], [{"product_id": "p"}])
            write(b, ["product_id", "value"], [{"product_id": "p", "value": "1"}])
            with self.assertRaisesRegex(ValueError, "Schemas differ"):
                shared.combine_rows([a, b], ["product_id"])
            write(a, ["product_id"], [{"product_id": ""}])
            with self.assertRaisesRegex(ValueError, "Empty entity key"):
                shared.combine_rows([a], ["product_id"])

    def test_distinct_products_are_appended_without_numeric_casting(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a.csv", Path(temp) / "b.csv"
            write(a, ["product_id", "value"], [{"product_id": "p1", "value": "001"}])
            write(b, ["product_id", "value"], [{"product_id": "p2", "value": "001"}])
            _, rows, _, conflicts = shared.combine_rows([a, b], ["product_id"])
            self.assertEqual(len(rows), 2)
            self.assertTrue(all(r["value"] == "001" for r in rows))
            self.assertFalse(conflicts)

    def test_failed_build_keeps_published_dataset(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "combined"
            output.mkdir()
            published = output / "products.csv"
            published.write_bytes(b"previous validated dataset")
            with patch.object(shared, "ROOT", root), patch.object(shared, "T1", root / "T1"), patch.object(
                shared, "OUTPUT", output
            ), patch.dict(shared.GROUPS, {"products": (("product_id",), ["missing.csv"])}, clear=True):
                with self.assertRaises(FileNotFoundError):
                    shared.build()
            self.assertEqual(published.read_bytes(), b"previous validated dataset")

    def test_sample_is_separate_and_modified_inputs_are_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "T1" / "inventory"
            (source / "sample").mkdir(parents=True)
            fields = ["product_id", "value"]
            write(source / "products.csv", fields, [{"product_id": "full", "value": "0"}])
            write(source / "sample/products.csv", fields, [{"product_id": "sample", "value": ""}])
            with patch.object(shared, "ROOT", root), patch.object(shared, "T1", root / "T1"), patch.object(
                shared, "OUTPUT", root / "combined"
            ), patch.dict(shared.GROUPS, {"products": (("product_id",), ["inventory/products.csv"])}, clear=True):
                shared.build()
                shared.build(sample=True)
                self.assertEqual(shared.load_exports()["products"][0]["product_id"], "full")
                self.assertEqual(shared.load_exports(sample=True)["products"][0]["product_id"], "sample")
                write(source / "products.csv", fields, [{"product_id": "full", "value": "1"}])
                with self.assertRaisesRegex(ValueError, "input changed"):
                    shared.load_exports()


class DownloadTests(unittest.TestCase):
    def test_dispatch_preserves_source_options_and_interpreter(self):
        with patch.object(download.subprocess, "run", return_value=subprocess.CompletedProcess([], 0)) as run:
            self.assertEqual(download.main(["linked", "--assets", "LNK_CPDAT", "--dry-run"]), 0)
        args = run.call_args.args[0]
        self.assertEqual(args[:2], [sys.executable, "-B"])
        self.assertEqual(args[-3:], ["--assets", "LNK_CPDAT", "--dry-run"])
        self.assertEqual(run.call_args.kwargs["cwd"], ROOT)

    def test_failed_batch_does_not_skip_independent_batches(self):
        with patch.dict(download.BATCHES, {"one": "one.py", "two": "two.py"}, clear=True), patch.object(
            download.subprocess, "run", side_effect=[subprocess.CompletedProcess([], 1), subprocess.CompletedProcess([], 0)]
        ) as run:
            self.assertEqual(download.main(["all", "--dry-run"]), 1)
            self.assertEqual(run.call_count, 2)

    def test_ambiguous_all_source_options_are_rejected(self):
        with patch.object(download.subprocess, "run") as run:
            with self.assertRaises(SystemExit):
                download.main(["all", "--sample"])
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
