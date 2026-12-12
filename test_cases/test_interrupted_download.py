"""Incomplete source transfers remain isolated and cannot publish partial files."""
from pathlib import Path
import http.client
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'downloads/sources'))
import acquire

class InterruptedDownloadTests(unittest.TestCase):
    def test_incomplete_http_response_is_recorded_and_partial_removed(self):
        class Response:
            headers = {}
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self, size): raise http.client.IncompleteRead(b'partial', 100)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'source.xlsx'
            with patch.object(acquire, 'resolve_target', return_value=target), patch.object(acquire, 'request', return_value=Response()):
                result = acquire.acquire(dict(source_id='source', file_name='source.xlsx', url='https://example.org/source.xlsx', landing_url=''), {}, target)
            self.assertEqual(result['status'], 'failed')
            self.assertIn('IncompleteRead', result['error'])
            self.assertFalse(target.exists())
            self.assertFalse(target.with_name(target.name + '.part').exists())

if __name__ == '__main__': unittest.main()
