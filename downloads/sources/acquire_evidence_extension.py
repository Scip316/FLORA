"""Acquire the reviewed product/reaction evidence extension with immutable snapshots."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re

import acquire as shared

ROOT = shared.PROJECT_ROOT
PLAN = ROOT / 'research notes/acquisition/evidence_extension_source_plan.csv'
MANIFEST = ROOT / 'research notes/acquisition/evidence_extension_source_manifest.csv'
RAW = ROOT / 'data/raw/evidence_extension'
FIELDS = ['asset_id', *shared.FIELDS, 'dataset_version', 'license', 'expected_bytes', 'expected_md5']


def target_for(row):
    if not re.fullmatch(r'EXT_[A-Z0-9_]+', row['asset_id']):
        raise ValueError('Invalid extension asset ID')
    name = row['file_name']
    if Path(name).name != name or '/' in name or '\\' in name:
        raise ValueError('Asset filename must be a basename')
    if Path(name).suffix not in {'.csv', '.tsv', '.json', '.zip'}:
        raise ValueError('Expected machine-readable dataset')
    return shared.resolve_target(row, RAW / row['asset_id'] / name)


def acquire_one(row, previous):
    result = shared.acquire({k: row.get(k, '') for k in ['source_id', 'file_name', 'url', 'landing_url']},
                            previous, target_for(row))
    result = dict(result)
    result.update({k: row.get(k, '') for k in ['asset_id', 'dataset_version', 'license', 'expected_bytes', 'expected_md5']})
    if result['status'] == 'acquired':
        path = target_for(row)
        if row['expected_bytes'] and path.stat().st_size != int(row['expected_bytes']):
            result.update(status='failed', error='Owner byte count mismatch; original retained')
        if row['expected_md5'] and hashlib.md5(path.read_bytes()).hexdigest() != row['expected_md5']:
            result.update(status='failed', error='Owner MD5 mismatch; original retained')
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets', nargs='+')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args(argv)
    plan = shared.read_csv(PLAN)
    ids = [r['asset_id'] for r in plan]
    if len(ids) != len(set(ids)) or len({r['url'] for r in plan}) != len(plan):
        raise ValueError('Duplicate source asset or URL')
    if args.assets:
        if set(args.assets) - set(ids):
            parser.error('Unknown asset')
        plan = [r for r in plan if r['asset_id'] in args.assets]
    for row in plan:
        target_for(row)
    if args.dry_run:
        print(json.dumps({'assets': [r['asset_id'] for r in plan], 'writes': False, 'network': False}))
        return
    old = shared.read_csv(MANIFEST) if MANIFEST.exists() else []
    previous = {r['url']: r for r in old if r['status'] == 'acquired'}
    results = {r['asset_id']: r for r in old}
    # Two requests at most, including PubChem; selective retries reuse verified originals.
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(acquire_one, row, previous) for row in plan]
        for future in as_completed(futures):
            row = future.result()
            results[row['asset_id']] = row
            temporary = MANIFEST.with_suffix('.csv.part')
            shared.write_csv(temporary, sorted(results.values(), key=lambda r: r['asset_id']), FIELDS)
            temporary.replace(MANIFEST)
            print(row['asset_id'], row['status'], row['error'][:180], flush=True)
    failures = [results[r['asset_id']] for r in plan if results[r['asset_id']]['status'] != 'acquired']
    print(json.dumps({'expected': len(plan), 'acquired': len(plan) - len(failures),
                      'failures': [{'asset_id': r['asset_id'], 'error': r['error']} for r in failures]}, indent=2))
    if failures:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
