"""Independently reconcile the added ToxVal sources and their published consumers.

Run --baseline before rebuilding, then run without arguments after full/sample
linked and product/reaction rebuilds. Original source files are never changed.
"""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import subprocess

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
GIT_ROOT = ROOT
METADATA = ROOT / 'EDA/metadata'
BASELINE = METADATA / 'toxicology_extension_baseline_2026-12-12.json'
RECEIPT = METADATA / 'toxicology_extension_validation_2026-12-12.json'
ADDITIONS = {'LNK_TVAL_IRIS', 'LNK_TVAL_HESS', 'LNK_TVAL_PPRTV',
             'LNK_TVAL_ATSDR', 'LNK_TVAL_CHEMIDPLUS', 'LNK_TVAL_ECHA'}
LINKED = ROOT / 'data/derived/T1/linked_databases'
EXTENSION = ROOT / 'data/derived/T1/product_reaction_database'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


def quote(name):
    return '"' + name.replace('"', '""') + '"'


def row_hashes(path, key):
    rows = read_csv(path)
    result = {r[key]: hashlib.sha256(json.dumps(r, sort_keys=True).encode()).hexdigest() for r in rows}
    assert len(result) == len(rows), ('duplicate key', path)
    return result


def retained_rows(before, after, corrections):
    assert set(corrections).issubset(before.keys() & after.keys())
    for key, original_hash in before.items():
        if key in corrections:
            change = corrections[key]
            assert change['before_hash'] == original_hash, key
            assert after[key] == change['after_hash'], key
        else:
            assert after[key] == original_hash, key
    return len(before) - len(corrections)


def baseline():
    assert not BASELINE.exists(), 'Baseline already exists; never replace it after a rebuild'
    data = {'revision': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
            'csv_hashes': {p.relative_to(ROOT).as_posix(): digest(p)
                           for parent in (LINKED, EXTENSION) for p in parent.rglob('*.csv')
                           if 'sample' not in p.relative_to(parent).parts
                           and p.stem in {'toxval_records','chemical_identity_links','chemical_coverage',
                           'source_assets','extraction_coverage','dataset_review','input_files',
                           'products','product_ingredients','general_product_combinations',
                           'human_clinical_outcomes','animal_toxicology','harvest_composition',
                           'fruit_residue_observations','crop_residue_rows','crop_residue_series',
                           'crop_residue_tokens','field_model_parameters','crop_metabolism_contexts',
                           'product_outcome_links','impact_records','product_components',
                           'product_component_impacts','product_evidence_coverage',
                           'extension_input_files','impact_chemical_references'}},
            'original_toxval_rows': row_hashes(LINKED / 'toxval_records.csv', 'record_id'),
            'original_impact_rows': row_hashes(EXTENSION / 'health/impact_records.csv', 'impact_id')}
    BASELINE.write_text(json.dumps(data, indent=2), encoding='utf-8')
    print('Saved pre-rebuild baseline:', len(data['csv_hashes']), 'CSV files', flush=True)


def parity(database, paths):
    counts = {}
    with sqlite3.connect(database.as_uri() + '?mode=ro', uri=True) as connection:
        assert connection.execute('PRAGMA integrity_check').fetchone()[0] == 'ok', database
        assert not connection.execute('PRAGMA foreign_key_check').fetchall(), database
        for table, path in paths.items():
            with path.open(encoding='utf-8-sig', newline='') as handle:
                reader = csv.reader(handle)
                fields = next(reader)
                expected = Counter(tuple(r) for r in reader)
            query = 'SELECT ' + ','.join(map(quote, fields)) + ' FROM ' + quote(table)
            actual = Counter(tuple('' if x is None else str(x) for x in r)
                             for r in connection.execute(query))
            assert actual == expected, ('CSV/SQLite mismatch', table, database)
            counts[table] = sum(actual.values())
    return counts


def validate():
    before = json.loads(BASELINE.read_text(encoding='utf-8'))
    corrections = json.loads((METADATA / 'toxicology_extension_scope_correction_2026-12-12.json').read_text(encoding='utf-8'))
    manifest = read_csv(ROOT / 'research notes/acquisition/linked_database_source_manifest.csv')
    plan = read_csv(ROOT / 'research notes/acquisition/linked_database_source_plan.csv')
    by_id = {r['asset_id']: r for r in manifest}
    assert len(by_id) == len(manifest) == len(plan) == 24
    assert {r['asset_id'] for r in plan} == set(by_id)
    original = subprocess.check_output(
        ['git', 'show', before['revision'] + ':research notes/acquisition/linked_database_source_manifest.csv'],
        cwd=GIT_ROOT).decode('utf-8-sig')
    for row in csv.DictReader(io.StringIO(original)):
        assert by_id[row['asset_id']] == row, ('changed prior manifest record', row['asset_id'])
    for row in manifest:
        p = ROOT / row['local_file']
        assert row['status'] == 'acquired', row['asset_id']
        assert p.stat().st_size == int(row['bytes'])
        assert digest(p) == row['sha256'], row['asset_id']
        if row['expected_bytes']:
            assert p.stat().st_size == int(row['expected_bytes'])

    summary = json.loads((LINKED / 'summary.json').read_text(encoding='utf-8'))
    linked_paths = {name: LINKED / (name + '.csv') for name in summary['rows']}
    linked_counts = parity(ROOT / summary['database'], linked_paths)
    records = read_csv(LINKED / 'toxval_records.csv')
    indexed = {r['record_id']: r for r in records}
    assert len(indexed) == len(records)
    targets = {r['casrn'] for r in read_csv(LINKED / 'chemicals.csv')}
    coverage = {r['source_asset_id']: r for r in read_csv(LINKED / 'extraction_coverage.csv')}
    source_counts = {}
    expected_ids = set()
    gains = Counter()
    for source in plan:
        aid = source['asset_id']
        if not aid.startswith('LNK_TVAL_') or aid.endswith(('_DICT', '_SOURCES')):
            continue
        frame = pd.read_excel(ROOT / by_id[aid]['local_file'], sheet_name='toxval',
                              dtype=str, keep_default_na=False)
        selected = 0
        columns=list(frame.columns); cas_column=columns.index('CASRN')
        for line, values in enumerate(frame.itertuples(index=False,name=None), 2):
            if values[cas_column] not in targets:
                continue
            row=dict(zip(columns,values))
            key = aid + '_' + str(line)
            expected_ids.add(key)
            actual = indexed[key]
            for field, value in row.items():
                assert actual['source_casrn' if field == 'CASRN' else field] == value, (key, field)
            assert actual['source_excel_row'] == str(line)
            assert actual['source_asset_id'] == aid
            assert actual['human_harm'] == 'unknown'
            if aid in ADDITIONS:
                gains[row['CASRN']] += 1
            selected += 1
        assert int(coverage[aid]['source_rows']) == len(frame)
        assert int(coverage[aid]['selected_rows']) == selected
        source_counts[aid] = {'source_rows': len(frame), 'selected_rows': selected}
    assert len(source_counts) == 11
    assert expected_ids == set(indexed)
    hashes = row_hashes(LINKED / 'toxval_records.csv', 'record_id')
    unchanged_tox = retained_rows(before['original_toxval_rows'], hashes, corrections['toxval_records'])
    assert len(records) == len(before['original_toxval_rows']) + sum(gains.values())

    extension_summary = json.loads((EXTENSION / 'summary.json').read_text(encoding='utf-8'))
    extension_paths = {k: ROOT / p for k, p in extension_summary['export_paths'].items()}
    extension_counts = parity(ROOT / extension_summary['database'], extension_paths)
    impact_hashes = row_hashes(EXTENSION / 'health/impact_records.csv', 'impact_id')
    unchanged_impacts = retained_rows(before['original_impact_rows'], impact_hashes, corrections['impact_records'])
    with sqlite3.connect((ROOT / extension_summary['database']).as_uri() + '?mode=ro', uri=True) as con:
        assert con.execute('SELECT count(*) FROM toxval_records').fetchone()[0] == len(records)
        assert con.execute('SELECT count(*) FROM impact_records WHERE source_table=?', ('toxval_records',)).fetchone()[0] == len(records)
        for row in con.execute('SELECT original_record_json,human_risk_level,reaction_consequence_established FROM impact_records'):
            assert row[1:] == ('unknown', 'False')
        for key,value,unit,qualifier,route,species,payload in con.execute(
                'SELECT source_record_id,value_original,unit_original,qualifier_original,route_original,species_original,original_record_json FROM impact_records WHERE source_table=\"toxval_records\"'):
            source=indexed[key]
            assert (value,unit,qualifier,route,species)==(source['TOXVAL_NUMERIC_ORIGINAL'],source['TOXVAL_UNITS_ORIGINAL'],source['QUALIFIER'],source['EXPOSURE_ROUTE'],source['SPECIES_COMMON']),key
            retained=json.loads(payload)
            assert all(retained[field]==original for field,original in source.items() if field!='value_numeric'),key
        chemical_rows=con.execute('SELECT casrn,declared_reference FROM impact_chemical_references').fetchall()
        assert {row[0] for row in chemical_rows} == {row[0] for row in con.execute("SELECT DISTINCT casrn FROM impact_records WHERE casrn IS NOT NULL AND casrn<>''")}
        assert all(flag == str(cas in targets) for cas,flag in chemical_rows)
        assert con.execute('SELECT count(*) FROM products').fetchone()[0] == 70
        assert con.execute('SELECT count(*) FROM general_product_combinations').fetchone()[0] == 2415

    changed = []
    allowed = {
        'source_assets', 'toxval_records', 'chemical_identity_links', 'chemical_coverage',
        'extraction_coverage', 'dataset_review', 'input_files', 'impact_records',
        'product_component_impacts', 'product_evidence_coverage', 'extension_input_files', 'impact_chemical_references',
    }
    for relative, old_hash in before['csv_hashes'].items():
        p = ROOT / relative
        if digest(p) != old_hash:
            assert p.stem in allowed, ('unexpected scientific CSV change', relative)
            changed.append(relative)
    sample_checks = {}
    for parent in (LINKED, EXTENSION):
        sample = parent / 'sample'
        sample_summary = json.loads((sample / 'summary.json').read_text(encoding='utf-8'))
        if parent == LINKED:
            sample_paths = {name: sample / (name + '.csv') for name in sample_summary['rows']}
            full_paths = linked_paths
        else:
            sample_paths = {name: ROOT / p for name, p in sample_summary['export_paths'].items()}
            full_paths = extension_paths
        parity(ROOT / sample_summary['database'], sample_paths)
        for name, path in sample_paths.items():
            assert digest(path) == digest(full_paths[name]), ('full/sample difference', name)
        sample_checks[parent.name] = len(sample_paths)
    result = {'date': '2026-12-13', 'batch_started': '2026-12-12', 'baseline_revision': before['revision'],
              'status': 'passed', 'source_assets_acquired_and_hash_verified': len(manifest),
              'additional_source_tables': sorted(ADDITIONS), 'toxval_sources': source_counts,
              'additional_records': sum(gains.values()), 'additional_records_by_cas': dict(gains),
              'toxval_total': len(records), 'linked_csv_sqlite_tables': len(linked_counts),
              'extension_csv_sqlite_tables': len(extension_counts),
              'extension_impact_records': extension_counts['impact_records'],
              'unchanged_prior_toxval_rows': unchanged_tox,
              'scope_only_corrected_prior_toxval_rows': len(corrections['toxval_records']),
              'unchanged_prior_impact_rows': unchanged_impacts,
              'scope_only_corrected_prior_impact_rows': len(corrections['impact_records']),
              'changed_csv_paths': changed, 'sample_csv_sqlite_and_full_hash_parity': sample_checks,
              'unchanged_csv_count': len(before['csv_hashes']) - len(changed),
              'database_sha256': digest(ROOT / extension_summary['database']),
              'limits': 'Reference evidence only; no new exact commercial-pair outcome or validated human-risk prediction.'}
    RECEIPT.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', action='store_true')
    parser.add_argument('--snapshot-root', type=Path,
                        help='Validate byte-verified copies made by snapshot_toxicology_audit.py')
    args = parser.parse_args()
    snapshot_proof = None
    if args.snapshot_root:
        if args.baseline:
            parser.error('Capture the original baseline in the actual project before making snapshots')
        snapshot_root = args.snapshot_root.resolve()
        proof_path = snapshot_root / 'snapshot_proof.json'
        snapshot_proof = json.loads(proof_path.read_text(encoding='utf-8'))
        assert Path(snapshot_proof['source_project']).resolve() == GIT_ROOT.resolve()
        for record in snapshot_proof['files']:
            original = (GIT_ROOT / record['path']).resolve()
            copied = (snapshot_root / record['path']).resolve()
            assert original.is_relative_to(GIT_ROOT.resolve()) and copied.is_relative_to(snapshot_root)
            stat = original.stat()
            assert (stat.st_size, stat.st_mtime_ns) == (record['bytes'], record['source_mtime_ns']), record['path']
            assert digest(copied) == record['sha256'], record['path']
        ROOT = snapshot_root
        METADATA = ROOT / 'EDA/metadata'
        BASELINE = METADATA / 'toxicology_extension_baseline_2026-12-12.json'
        RECEIPT = METADATA / 'toxicology_extension_validation_2026-12-12.json'
        LINKED = ROOT / 'data/derived/T1/linked_databases'
        EXTENSION = ROOT / 'data/derived/T1/product_reaction_database'
    baseline() if args.baseline else validate()
    if snapshot_proof:
        # Recheck actual published bytes, not just snapshot files or timestamps.
        for record in snapshot_proof['files']:
            assert digest(GIT_ROOT / record['path']) == record['sha256'], record['path']
        result = json.loads(RECEIPT.read_text(encoding='utf-8'))
        result.update(published_project=str(GIT_ROOT), audit_snapshot=str(ROOT),
                      byte_verified_published_files=len(snapshot_proof['files']),
                      snapshot_proof_sha256=digest(ROOT / 'snapshot_proof.json'))
        RECEIPT.write_text(json.dumps(result, indent=2), encoding='utf-8')
        destination = GIT_ROOT / 'EDA/metadata' / RECEIPT.name
        staged = destination.with_suffix('.json.part')
        staged.write_bytes(RECEIPT.read_bytes())
        staged.replace(destination)
        print('Actual published files rehashed and verified; receipt published to', destination, flush=True)
