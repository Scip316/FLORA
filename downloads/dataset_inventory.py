"""Reconcile download routes/manifests into current CSV and Excel navigation."""
import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ACQUISITION = ROOT / 'research notes/acquisition'
CATALOGUES = ROOT / 'research notes/catalogues'
CSV_PATH = CATALOGUES / 'dataset_downloads.csv'
OUTPUT_PATH = CATALOGUES / 'dataset_outputs.csv'
WORKBOOK = CATALOGUES / 'research_catalog.xlsx'
# Source-specific records remain authoritative; no URL or local file is guessed.
BATCHES = {
    'scientific': ('scientific_source_plan.csv', 'acquisition_manifest.csv', 'source_coverage'),
    'chemistry': (None, 'chemistry_formula_manifest.csv', 'chemistry'),
    'manufacturer': (None, '../../data/catalogues/manufacturer_source_manifest.csv', 'products'),
    'preharvest': ('preharvest_source_plan.csv', 'preharvest_source_manifest.csv', 'reactions'),
    'health-case': ('chemical_health_case_plan.csv', 'chemical_health_case_manifest.csv', 'health'),
    'retail': ('retail_source_plan.csv', 'retail_source_manifest.csv', 'products'),
    'product-chemistry': ('product_chemistry_source_plan.csv', 'product_chemistry_source_manifest.csv', 'products'),
    'collection': ('retail_collection_plan.csv', 'retail_collection_manifest.csv', 'products'),
    'reaction-health': ('reaction_health_source_plan.csv', 'reaction_health_source_manifest.csv', 'reactions'),
    'product-chain': ('product_chain_source_plan.csv', 'product_chain_source_manifest.csv', 'products'),
    'linked': ('linked_database_source_plan.csv', 'linked_database_source_manifest.csv', 'integration'),
    'evidence-extension': ('evidence_extension_source_plan.csv', 'evidence_extension_source_manifest.csv', 'integration'),
}
FIELDS = ['category', 'batch', 'source_id', 'asset_id', 'file_name', 'dataset_version',
          'website_url', 'download_url', 'local_file', 'acquisition_status', 'local_status',
          'bytes', 'sha256', 'retrieved_at_utc', 'plan_file', 'manifest_file', 'notes']


def read(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def relative(path):
    return Path(path).resolve().relative_to(ROOT.resolve()).as_posix()


def route_key(row):
    return row.get('asset_id') or '|'.join((row.get('source_id', ''), row.get('url', '') or row.get('file_name', '')))


def category_for(batch, default, row):
    ident = row.get('asset_id', '')
    if batch == 'evidence-extension':
        if ident.startswith('EXT_APVMA_'): return 'products'
        if ident.startswith('EXT_SOIL_'): return 'soil'
        if ident.startswith('EXT_EXPOSOME_'): return 'reactions'
        if ident.startswith('EXT_PUBCHEM_'): return 'chemistry'
    if batch == 'linked':
        if ident.startswith('LNK_RHEA'): return 'reactions'
        if ident.startswith('LNK_CHEBI'): return 'chemistry'
        if ident.startswith('LNK_CPDAT'): return 'products'
        if ident.startswith(('LNK_TREF', 'LNK_TVAL')): return 'health'
        if ident.startswith('LNK_PDP'): return 'monitoring'
    return default


def collect_downloads(root=None):
    if root is not None and Path(root).resolve() != ROOT.resolve():
        raise ValueError('Use module ROOT for an isolated inventory')
    catalogue_path = CATALOGUES / 'database_catalog.csv'
    sites = {r['source_id']: r.get('primary_url', '') for r in read(catalogue_path)} if catalogue_path.exists() else {}
    result = []
    for batch, (plan_name, manifest_name, category) in BATCHES.items():
        manifest_path = (ACQUISITION / manifest_name).resolve()
        manifest = read(manifest_path)
        plan_path = ACQUISITION / plan_name if plan_name else None
        plans = read(plan_path) if plan_path else []
        # Retain manifest-only alternatives/failures as well as unattempted plan rows.
        by_key = {}
        for row in plans:
            key = route_key(row)
            if key in by_key:
                raise ValueError('Duplicate planned identity: ' + batch + ':' + key)
            by_key[key] = dict(row)
        seen = set()
        for row in manifest:
            key = route_key(row)
            if key in seen:
                raise ValueError('Duplicate manifest identity: ' + batch + ':' + key)
            seen.add(key)
            if key in by_key and by_key[key].get('url') and row.get('url') != by_key[key]['url']:
                raise ValueError('Plan/manifest URL conflict: ' + batch + ':' + key)
            by_key[key] = {**by_key.get(key, {}), **row}
        for key, row in sorted(by_key.items()):
            local = row.get('local_file', '')
            local_status = 'not_recorded'
            if local:
                path = (ROOT / local).resolve()
                if not path.is_relative_to(ROOT.resolve()):
                    raise ValueError('Local path escapes project: ' + local)
                if not path.is_file(): local_status = 'missing'
                elif row.get('bytes') and path.stat().st_size != int(row['bytes']): local_status = 'size_mismatch'
                else: local_status = 'present_size_matches' if row.get('bytes') else 'present_size_unverified'
            url = row.get('url', '')
            website = row.get('landing_url') or sites.get(row.get('source_id', ''), '')
            if not website and url:
                parts = urlsplit(url)
                website = parts.scheme + '://' + parts.netloc if parts.scheme in {'http', 'https'} else ''
            result.append(dict(zip(FIELDS, [category_for(batch, category, row), batch, row.get('source_id', ''),
                row.get('asset_id', ''), row.get('file_name') or (Path(local).name if local else ''),
                row.get('dataset_version', ''), website, url, local, row.get('status', 'not_attempted'), local_status,
                row.get('bytes', ''), row.get('sha256', ''), row.get('retrieved_at_utc', ''),
                relative(plan_path) if plan_path else '', relative(manifest_path), row.get('error') or row.get('purpose', '')])))
    return sorted(result, key=lambda r: (r['category'], r['batch'], r['asset_id'], r['source_id'], r['download_url']))


def collect_outputs():
    rows = []
    # Metadata only: scientific values remain in ignored generated files.
    for path in sorted((ROOT / 'data/derived').rglob('*')):
        if not path.is_file() or path.suffix not in {'.csv', '.sqlite', '.xlsx'}:
            continue
        rel = path.relative_to(ROOT / 'data/derived')
        rows.append({'owner': rel.parts[0], 'category': path.parent.name, 'file_name': path.name,
                     'local_file': relative(path), 'format': path.suffix[1:], 'bytes': path.stat().st_size,
                     'sample': str('sample' in path.parts or any(p.endswith('_sample') for p in path.parts)),
                     'download_url': '', 'website_url': '',
                     'location_type': 'generated_locally_not_a_remote_download',
                     'source_inventory': relative(CSV_PATH)})
    return rows


def write_csv(path, rows, fields):
    temporary = path.with_suffix('.csv.part')
    with temporary.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fields)
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def update_workbook(downloads, outputs):
    from openpyxl import load_workbook
    from openpyxl.styles import Font
    workbook = load_workbook(WORKBOOK)
    for title, rows in [('Dataset downloads', downloads), ('Dataset outputs', outputs)]:
        if title in workbook:
            del workbook[title]
        sheet = workbook.create_sheet(title, 1 if title == 'Dataset downloads' else 2)
        fields = list(rows[0])
        sheet.append(fields)
        for row in rows:
            sheet.append([row[f] for f in fields])
        sheet.freeze_panes = 'A2'
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]: cell.font = Font(bold=True)
        for index, field in enumerate(fields, 1):
            from openpyxl.utils import get_column_letter
            sheet.column_dimensions[get_column_letter(index)].width = 48 if 'url' in field or 'file' in field else 24
            if field in {'website_url', 'download_url'}:
                for cells in sheet.iter_rows(min_row=2, min_col=index, max_col=index):
                    if cells[0].value and str(cells[0].value).startswith(('http://', 'https://')):
                        cells[0].hyperlink = cells[0].value
                        cells[0].style = 'Hyperlink'
    if 'Read me' in workbook:
        sheet = workbook['Read me']
        if 'Read me archive' not in workbook:
            workbook.copy_worksheet(sheet).title = 'Read me archive'
        acquired = sum(r.get('acquisition_status') == 'acquired' for r in downloads)
        present = sum(r.get('local_status') == 'present_size_matches' for r in downloads)
        for label, value in [
                             ('Purpose', 'Current routes/statuses: Dataset downloads. Local generated datasets: Dataset outputs. Other sheets retain their discovery scope and source dates.'),
                             ('Phase', 'Product A/B component, interaction, crop/fruit and human-health evidence research; unsupported outcomes remain unknown.'),
                             ('Scope', 'Planting through harvest. Post-harvest factors are outside scenario inputs; source-study route, dose and matrix remain necessary context.'),
                             ('Review status', f'{len(downloads)} source plan/manifest routes across {len(BATCHES)} batches. Original discovery sheets are separate source-time inventories.'),
                             ('Navigation', 'Start with Dataset downloads and Dataset outputs, then README.md and docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md.'),
                             ('Downloaded files', f'{acquired} acquired entries; {present} local files match recorded size. {len(downloads)-acquired} routes have no acquired outcome. See source manifests for hashes/dates.'),
                             ('Focused notes', 'docs/research/chemical_health/chemical_food_health.md; source findings retain their conditions, evidence systems and limits.'),
                             ('Inventory generated UTC', datetime.now(timezone.utc).isoformat()),
                             ('Rebuild', 'python -B downloads/dataset_inventory.py')]:
            existing = next((r for r in range(1, sheet.max_row + 1) if sheet.cell(r, 1).value == label), None)
            if existing:
                sheet.cell(existing, 2).value = value
            else:
                sheet.append([label, value])
    temporary = WORKBOOK.with_suffix('.xlsx.part')
    workbook.save(temporary)
    temporary.replace(WORKBOOK)
    workbook.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv-only', action='store_true')
    args = parser.parse_args(argv)
    downloads, outputs = collect_downloads(), collect_outputs()
    if not downloads or not outputs:
        raise ValueError('Expected download routes and local dataset outputs')
    CATALOGUES.mkdir(parents=True, exist_ok=True)
    write_csv(CSV_PATH, downloads, FIELDS)
    write_csv(OUTPUT_PATH, outputs, list(outputs[0]))
    if not args.csv_only:
        update_workbook(downloads, outputs)
    print('Download routes:', len(downloads), '; generated outputs:', len(outputs), '; batches:', len(BATCHES))
    return downloads, outputs


if __name__ == '__main__':
    main()
