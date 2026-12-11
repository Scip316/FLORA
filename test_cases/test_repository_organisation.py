"""Download inventory and categorical export boundary checks."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'downloads'))
sys.path.insert(0, str(ROOT / 'EDA/scripts'))
import dataset_inventory as inventory
from notebook_support import load_module
database = load_module('product_reaction_database')


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


class OrganisationTests(unittest.TestCase):
    def test_categories_are_explicit_and_unknown_names_are_refused(self):
        self.assertEqual(database.export_path(Path('out'), 'reaction_catalog'), Path('out/reactions/reaction_catalog.csv'))
        self.assertEqual(database.export_path(Path('out'), 'product_components'), Path('out/products/product_components.csv'))
        with self.assertRaises(ValueError):
            database.export_path(Path('out'), '../outside')

    def test_inventory_preserves_unattempted_and_manifest_only_routes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            acq = root / 'acquisition'
            write(acq/'plan.csv', [{'asset_id': 'PLANNED', 'source_id': 'S', 'url': 'https://example.org/planned.csv'}])
            write(acq/'manifest.csv', [{'asset_id': 'ALTERNATIVE', 'source_id': 'S', 'url': 'https://example.org/alternative.csv', 'status': 'failed', 'error': '404'}])
            with patch.object(inventory, 'ROOT', root), patch.object(inventory, 'ACQUISITION', acq), patch.object(
                inventory, 'CATALOGUES', root/'catalogues'
            ), patch.dict(inventory.BATCHES, {'batch': ('plan.csv', 'manifest.csv', 'chemistry')}, clear=True):
                rows = inventory.collect_downloads()
            self.assertEqual({r['asset_id'] for r in rows}, {'PLANNED', 'ALTERNATIVE'})
            planned = next(r for r in rows if r['asset_id'] == 'PLANNED')
            self.assertEqual(planned['acquisition_status'], 'not_attempted')
            self.assertEqual(planned['local_file'], '')
            alternative = next(r for r in rows if r['asset_id'] == 'ALTERNATIVE')
            self.assertEqual(alternative['acquisition_status'], 'failed')
            self.assertEqual(alternative['notes'], '404')

    def test_inventory_refuses_conflicting_asset_urls(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write(root/'plan.csv', [{'asset_id': 'A', 'url': 'https://example.org/one.csv'}])
            write(root/'manifest.csv', [{'asset_id': 'A', 'url': 'https://example.org/two.csv'}])
            with patch.object(inventory, 'ROOT', root), patch.object(inventory, 'ACQUISITION', root), patch.object(
                inventory, 'CATALOGUES', root/'catalogues'
            ), patch.dict(inventory.BATCHES, {'batch': ('plan.csv', 'manifest.csv', 'chemistry')}, clear=True):
                with self.assertRaisesRegex(ValueError, 'URL conflict'):
                    inventory.collect_downloads()

    def test_inventory_distinguishes_acquired_status_from_missing_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write(root/'manifest.csv', [{'asset_id': 'A', 'url': 'https://example.org/a.csv', 'local_file': 'absent.csv', 'status': 'acquired'}])
            with patch.object(inventory, 'ROOT', root), patch.object(inventory, 'ACQUISITION', root), patch.object(
                inventory, 'CATALOGUES', root/'catalogues'
            ), patch.dict(inventory.BATCHES, {'batch': (None, 'manifest.csv', 'chemistry')}, clear=True):
                row = inventory.collect_downloads()[0]
            self.assertEqual(row['acquisition_status'], 'acquired')
            self.assertEqual(row['local_status'], 'missing')

    def test_workbook_refresh_preserves_unrelated_sheets_and_is_idempotent(self):
        from openpyxl import Workbook, load_workbook
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'catalogue.xlsx'
            workbook = Workbook()
            workbook.active.title = 'Read me'
            workbook.create_sheet('User notes').append(['keep this exact content'])
            workbook.save(path)
            with patch.object(inventory, 'WORKBOOK', path):
                for _ in range(2):
                    inventory.update_workbook([{'download_url': 'https://example.org/a.csv'}], [{'local_file': 'out.csv'}])
            workbook = load_workbook(path)
            self.assertEqual(workbook['User notes']['A1'].value, 'keep this exact content')
            self.assertEqual(workbook['Dataset downloads'].max_row, 2)
            labels = [r[0] for r in workbook['Read me'].values]
            self.assertEqual(labels.count('Rebuild'), 1)
            self.assertEqual(labels.count('Inventory generated UTC'), 1)
            workbook.close()

    @unittest.skipUnless(sys.platform == 'win32', 'Windows batch acceptance')
    def test_batch_preserves_download_failure_after_inventory_refresh(self):
        with tempfile.TemporaryDirectory(prefix='flora download ') as temp:
            root = Path(temp)
            folder = root/'downloads'
            folder.mkdir()
            shutil.copyfile(ROOT/'downloads/download_all.bat', folder/'download_all.bat')
            (folder/'download.py').write_text('raise SystemExit(7)\n', encoding='utf-8')
            marker = folder/'refreshed.txt'
            (folder/'dataset_inventory.py').write_text("from pathlib import Path\nPath(__file__).with_name('refreshed.txt').write_text('refreshed')\n", encoding='utf-8')
            command = 'cmd.exe /d /s /c ""' + str(folder/'download_all.bat') + '"'
            result = subprocess.run(command+'"', capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(result.returncode, 7, result.stderr)
            self.assertTrue(marker.exists())
            marker.unlink()
            result = subprocess.run(command+' --dry-run"', capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(result.returncode, 7, result.stderr)
            self.assertFalse(marker.exists())


if __name__ == '__main__':
    unittest.main()
