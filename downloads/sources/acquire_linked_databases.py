"""Acquire the finite, machine-readable linked-database plan immutably."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import gzip
from pathlib import Path
import re

import acquire as shared

ROOT=shared.PROJECT_ROOT
PLAN=ROOT/'research notes/acquisition/linked_database_source_plan.csv'
MANIFEST=ROOT/'research notes/acquisition/linked_database_source_manifest.csv'
RAW=ROOT/'data/raw/linked_databases'
FIELDS=['asset_id',*shared.FIELDS,'dataset_version','expected_bytes']


def target_for(row):
    if not re.fullmatch(r'LNK_[A-Z0-9_]+',row['asset_id']):raise ValueError('Invalid linked asset ID')
    name=row['file_name']
    if Path(name).name!=name or '/' in name or '\\' in name:raise ValueError('Asset filename must be a basename')
    if Path(name).suffix not in {'.csv','.json','.xlsx','.zip','.tsv','.gz'}:raise ValueError('Expected machine-readable dataset')
    if not row['url'].startswith('https://'):raise ValueError('Explicit HTTPS source required')
    return shared.resolve_target(row,RAW/row['asset_id']/name)


def acquire_one(row,previous):
    result=shared.acquire({k:row.get(k,'') for k in ['source_id','file_name','url','landing_url']},previous,target_for(row))
    result.update(asset_id=row['asset_id'],dataset_version=row['dataset_version'],expected_bytes=row.get('expected_bytes',''))
    if result['status']=='acquired' and target_for(row).suffix=='.gz':
        try:
            with gzip.open(target_for(row),'rb') as handle:
                while handle.read(1024*1024):pass
        except (OSError,EOFError) as error:
            result.update(status='failed',error='Invalid gzip stream; immutable bytes retained: '+str(error))
    if result['status']=='acquired' and result['expected_bytes'] and int(result['bytes'])!=int(result['expected_bytes']):
        result.update(status='failed',error='Source byte count differs from owner metadata; immutable bytes retained for review')
    return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets',nargs='+');parser.add_argument('--dry-run',action='store_true')
    parser.add_argument('--recover-complete',action='store_true',help='Recover complete files from an interrupted pre-manifest batch; requires owner byte count and structural validation')
    args=parser.parse_args(argv);plan=shared.read_csv(PLAN)
    ids=[r['asset_id'] for r in plan]
    if len(ids)!=len(set(ids)) or len({r['url'] for r in plan})!=len(plan):raise ValueError('Duplicate source asset/URL')
    if args.assets:
        if set(args.assets)-set(ids):parser.error('Unknown asset')
        plan=[r for r in plan if r['asset_id'] in args.assets]
    for row in plan:target_for(row)
    if args.dry_run:
        import json
        print(json.dumps(dict(assets=[r['asset_id'] for r in plan],writes=False,network=False,limit_bytes=shared.LIMIT)));return
    old=shared.read_csv(MANIFEST) if MANIFEST.exists() else []
    previous={r['url']:r for r in old};by_id={r['asset_id']:r for r in old}
    if args.recover_complete:
        for row in plan:
            path=target_for(row)
            if path.exists() and row['url'] not in previous:
                if not row.get('expected_bytes') or path.stat().st_size!=int(row['expected_bytes']):
                    raise ValueError('Recovery requires exact owner byte count: '+row['asset_id'])
                shared.validate(path,path.name)
                recovered=dict.fromkeys(FIELDS,'')
                recovered.update({k:row.get(k,'') for k in FIELDS})
                recovered.update(status='acquired',local_file=path.relative_to(ROOT).as_posix(),bytes=path.stat().st_size,
                                 sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                                 retrieved_at_utc=datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat(),
                                 error='Recovered completed file after interrupted batch; owner byte count and structure verified; HTTP headers unavailable')
                previous[row['url']]=recovered;by_id[row['asset_id']]=recovered
    def checkpoint():
        temporary=MANIFEST.with_suffix('.csv.part');shared.write_csv(temporary,list(by_id.values()),FIELDS);temporary.replace(MANIFEST)
    checkpoint()
    results=[]
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures=[pool.submit(acquire_one,row,previous) for row in plan]
        for future in as_completed(futures):
            result=future.result();results.append(result);by_id[result['asset_id']]=result;checkpoint()
            print(result['asset_id'],result['status'],flush=True)
    import json
    print(json.dumps(dict(expected=len(plan),acquired=sum(r['status']=='acquired' for r in results),failed=[dict(asset_id=r['asset_id'],error=r['error']) for r in results if r['status']!='acquired']),indent=2))
    if any(r['status']!='acquired' for r in results):raise SystemExit(1)


if __name__=='__main__':main()
