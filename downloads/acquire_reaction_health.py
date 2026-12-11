"""Acquire the finite reaction/health/food source plan without replacing originals."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json

import acquire as shared
import acquire_preharvest as snapshots

ROOT=shared.PROJECT_ROOT
PLAN=ROOT/'research notes/acquisition/reaction_health_source_plan.csv'
MANIFEST=ROOT/'research notes/acquisition/reaction_health_source_manifest.csv'
RAW=ROOT/'data/raw/reaction_health'
SAMPLE={'PAIR_MAL_PBO_2010','PBO_WHO_2023','MD_EFSA_PMC'}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets',nargs='+');parser.add_argument('--sample',action='store_true')
    parser.add_argument('--dry-run',action='store_true');args=parser.parse_args(argv)
    plan=shared.read_csv(PLAN)
    ids=[r['asset_id'] for r in plan]
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate source identity')
    if args.assets:
        if set(args.assets)-set(ids):parser.error('Unknown requested source')
        plan=[r for r in plan if r['asset_id'] in args.assets]
    if args.sample:plan=[r for r in plan if r['asset_id'] in SAMPLE]
    for row in plan:snapshots.target_for(row,RAW)
    if args.dry_run:
        print(json.dumps(dict(assets=[r['asset_id'] for r in plan],writes=False,network=False)));return
    previous={r['asset_id']:r for r in shared.read_csv(MANIFEST)} if MANIFEST.exists() else {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        results=list(pool.map(lambda r:snapshots.acquire_one(r,previous,RAW),plan))
    previous.update({r['asset_id']:r for r in results})
    MANIFEST.parent.mkdir(parents=True,exist_ok=True)
    temporary=MANIFEST.with_suffix('.csv.part')
    shared.write_csv(temporary,list(previous.values()),snapshots.FIELDS);temporary.replace(MANIFEST)
    print(json.dumps(dict(expected=len(plan),acquired=sum(r['status']=='acquired' for r in results),
        failed=[dict(asset_id=r['asset_id'],error=r['error']) for r in results if r['status']!='acquired']),indent=2))
    if any(r['status']!='acquired' for r in results):raise SystemExit(1)


if __name__=='__main__':main()
