"""Targeted downloader checks using local fixture PDFs and no network."""
from contextlib import contextmanager
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from pypdf import PdfWriter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'downloads/sources'))
import acquire as shared
import acquire_manufacturer_sources as supplemental


def pdf_bytes():
    buffer = io.BytesIO()
    writer = PdfWriter(); writer.add_blank_page(width=100, height=100); writer.write(buffer)
    return buffer.getvalue()


@contextmanager
def response(content):
    buffer = io.BytesIO(content)
    yield SimpleNamespace(headers={'Content-Length': str(len(content)), 'Content-Type': 'application/pdf'}, read=buffer.read)


class SupplementalDownloadTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='flora_supplemental_test_')
        self.root = Path(self.temporary.name).resolve()
        self.assertTrue(self.root.is_relative_to(Path(tempfile.gettempdir()).resolve()))
        self.addCleanup(self.clean_temporary)
        self.raw = self.root / 'data/raw'
        self.patches = [patch.object(shared, 'PROJECT_ROOT', self.root),
            patch.object(shared, 'ROOT', self.root / 'data'), patch.object(shared, 'RAW', self.raw),
            patch.object(supplemental, 'SUPPLEMENTAL_RAW', self.raw / 'manufacturer_labels'),
            patch.object(supplemental, 'MANIFEST', self.root / 'manifest.csv')]
        for item in self.patches:
            item.start(); self.addCleanup(item.stop)
        self.content = pdf_bytes()
        self.row = dict(source_id='TEST_SOURCE', url='https://example.test/label.pdf',
            local_file='data/raw/manufacturer_labels/labels/label.pdf', bytes=str(len(self.content)),
            sha256=hashlib.sha256(self.content).hexdigest(), pages='1', status='acquired',
            role='fixture; preserve this metadata', retrieved_at_utc='2026-11-30T00:00:00+00:00', error='')

    def clean_temporary(self):
        self.assertTrue(self.root.is_relative_to(Path(tempfile.gettempdir()).resolve()))
        self.assertTrue(self.root.name.startswith('flora_supplemental_test_'))
        self.temporary.cleanup()

    def target(self):
        return self.root / self.row['local_file']

    def write_target(self):
        self.target().parent.mkdir(parents=True, exist_ok=True)
        self.target().write_bytes(self.content)

    def test_existing_known_pdf_reuses_without_network_or_metadata_loss(self):
        self.write_target()
        with patch.object(shared, 'request', side_effect=AssertionError('Unexpected network')) as request:
            actual = supplemental.acquire_source(self.row)
        self.assertEqual(actual, self.row)
        self.assertEqual(self.target().read_bytes(), self.content)
        request.assert_not_called()

    def test_existing_hash_mismatch_is_not_overwritten(self):
        self.write_target(); row = dict(self.row, sha256='0' * 64)
        with patch.object(shared, 'request', side_effect=AssertionError('Unexpected network')) as request:
            actual = supplemental.acquire_source(row)
        self.assertEqual(actual['status'], 'failed'); self.assertIn('SHA-256', actual['error'])
        self.assertEqual(self.target().read_bytes(), self.content); request.assert_not_called()

    def test_existing_page_mismatch_is_rejected(self):
        self.write_target()
        actual = supplemental.acquire_source(dict(self.row, pages='2'))
        self.assertEqual(actual['status'], 'failed'); self.assertIn('page count', actual['error'])
        self.assertEqual(self.target().read_bytes(), self.content)

    def test_wrong_download_version_never_reaches_final_path(self):
        altered = self.content.replace(b'%PDF-1.3', b'%PDF-1.4', 1)
        self.assertNotEqual(altered, self.content); self.assertEqual(len(altered), len(self.content))
        with patch.object(shared, 'request', return_value=response(altered)):
            actual = supplemental.acquire_source(self.row)
        self.assertEqual(actual['status'], 'failed'); self.assertIn('SHA-256', actual['error'])
        self.assertFalse(self.target().exists())
        self.assertFalse(list(self.raw.glob('.manufacturer_download_*')))

    def test_verified_download_is_published_only_after_checks(self):
        with patch.object(shared, 'request', return_value=response(self.content)):
            actual = supplemental.acquire_source(self.row)
        self.assertEqual(actual['status'], 'acquired')
        self.assertEqual(self.target().read_bytes(), self.content)
        self.assertEqual(actual['role'], self.row['role']); self.assertEqual(actual['sha256'], self.row['sha256'])
        self.assertFalse(list(self.raw.glob('.manufacturer_download_*')))

    def test_optional_target_traversal_is_rejected_before_network(self):
        row = supplemental.core_row(self.row, self.target())
        with patch.object(shared, 'request', side_effect=AssertionError('Unexpected network')) as request:
            actual = shared.acquire(row, {}, target_path=self.root / 'outside.pdf')
        self.assertEqual(actual['status'], 'failed'); self.assertIn('inside data/raw', actual['error'])
        self.assertFalse((self.root / 'outside.pdf').exists()); request.assert_not_called()

    def test_manifest_path_traversal_is_rejected(self):
        with self.assertRaises(ValueError):
            supplemental.source_target(dict(self.row, local_file='../outside.pdf'))

    def test_default_acquire_reuse_remains_compatible(self):
        row = dict(source_id='DB_TEST', file_name='old.pdf', url=self.row['url'])
        path = self.raw / 'DB_TEST/old.pdf'; path.parent.mkdir(parents=True); path.write_bytes(self.content)
        old = dict(row, sha256=self.row['sha256'], status='acquired', extra='unchanged')
        with patch.object(shared, 'request', side_effect=AssertionError('Unexpected network')) as request:
            actual = shared.acquire(row, {self.row['url']: old})
        self.assertEqual(actual, old); request.assert_not_called()

    def test_dry_run_never_requests_or_rewrites_manifest(self):
        with supplemental.MANIFEST.open('w', encoding='utf-8', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=supplemental.FIELDS); writer.writeheader(); writer.writerow(self.row)
        before = supplemental.MANIFEST.read_bytes()
        output = io.StringIO()
        with patch.object(sys, 'argv', ['acquire_manufacturer_sources.py', '--dry-run']), \
             patch.object(shared, 'request', side_effect=AssertionError('Unexpected network')) as request, \
             patch('sys.stdout', output):
            supplemental.main()
        self.assertEqual(json.loads(output.getvalue())['entries'], 1)
        self.assertEqual(supplemental.MANIFEST.read_bytes(), before)
        self.assertFalse(self.raw.exists()); request.assert_not_called()


if __name__ == '__main__':
    unittest.main()
