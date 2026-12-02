"""Notebook imports preserve source semantics without executing result cells."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "EDA/scripts"))
import notebook_support as support


def notebook():
    return {"nbformat": 4, "nbformat_minor": 5, "metadata": {}, "cells": [
        {"cell_type": "code", "id": "definitions", "metadata": {"tags": ["flora-library"]},
         "source": "VALUE = 3\ndef main():\n    raise RuntimeError('must not run')\n",
         "execution_count": None, "outputs": []},
        {"cell_type": "code", "id": "findings", "metadata": {},
         "source": "raise RuntimeError('findings must not run on import')",
         "execution_count": None, "outputs": []}]}


class NotebookSupportTests(unittest.TestCase):
    def test_saved_outputs_do_not_change_source_fingerprint(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "test.ipynb"
            book = notebook(); path.write_text(json.dumps(book), encoding="utf-8")
            original = support.source_sha256(path)
            book["cells"][0]["execution_count"] = 3
            book["cells"][0]["outputs"] = [{"output_type": "stream", "name": "stdout", "text": "result"}]
            path.write_text(json.dumps(book), encoding="utf-8")
            self.assertEqual(support.source_sha256(path), original)
            book["cells"][0]["source"] += "VALUE = 4\n"
            path.write_text(json.dumps(book), encoding="utf-8")
            self.assertNotEqual(support.source_sha256(path), original)

    def test_import_tags_are_part_of_source_identity(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "test.ipynb"; book = notebook()
            path.write_text(json.dumps(book), encoding="utf-8"); original = support.source_sha256(path)
            book["cells"][0]["metadata"]["tags"] = []
            path.write_text(json.dumps(book), encoding="utf-8")
            self.assertNotEqual(support.source_sha256(path), original)

    def test_only_tagged_definitions_load_without_running_main(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); path = root / "test.ipynb"
            book = notebook(); book["cells"][0]["source"] = book["cells"][0]["source"].splitlines(keepends=True)
            path.write_text(json.dumps(book), encoding="utf-8")
            with patch.object(support, "PROJECT_ROOT", root), patch.dict(support.NOTEBOOKS, {"test": "test.ipynb"}), patch.dict(support.DEPENDENCIES, {"test": []}):
                namespace = {"__name__": "test"}; support.load_into("test", namespace)
                self.assertEqual(namespace["VALUE"], 3)
                self.assertTrue(callable(namespace["main"]))
                self.assertEqual(namespace["__file__"], str(path))

    def test_missing_definitions_and_duplicate_cell_ids_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); path = root / "test.ipynb"; book = notebook()
            book["cells"][0]["metadata"] = {}; path.write_text(json.dumps(book), encoding="utf-8")
            with patch.object(support, "PROJECT_ROOT", root), patch.dict(support.NOTEBOOKS, {"test": "test.ipynb"}), patch.dict(support.DEPENDENCIES, {"test": []}):
                with self.assertRaisesRegex(ValueError, "No importable"):
                    support.load_into("test", {"__name__": "test"})
            book["cells"][1]["id"] = "definitions"; path.write_text(json.dumps(book), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                support.read_notebook(path)

    def test_raw_file_hashing_keeps_original_byte_semantics(self):
        import hashlib
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "source.csv"; content = b"value\r\n<0.1\r\n"
            path.write_bytes(content)
            self.assertEqual(support.source_sha256(path), hashlib.sha256(content).hexdigest())
            self.assertEqual(support.source_size(path), len(content))
            self.assertEqual(support.hash_basis(path), "file_bytes")


if __name__ == "__main__":
    unittest.main()
