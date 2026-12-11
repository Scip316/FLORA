"""Acquire public retail/manufacturer snapshots with exact URL/hash provenance."""
import argparse
import concurrent.futures
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import time
import urllib.error
import urllib.parse
import urllib.request

import acquire as shared
import acquire_preharvest as snapshots

ROOT=shared.PROJECT_ROOT
PLAN=ROOT/'research notes/acquisition/retail_collection_plan.csv'
MANIFEST=ROOT/'research notes/acquisition/retail_collection_manifest.csv'
RAW=ROOT/'data/raw/retail_collection'
PLAN_FIELDS=['asset_id','source_id','file_name','url','landing_url','kind','required_markers','user_agent','role','scope']


def publish(temporary,target):
    # Windows editor/indexer read handles can briefly deny an atomic replacement.
    for delay in [0.1,0.3,0.7]:
        try:
            temporary.replace(target)
            return
        except PermissionError:
            time.sleep(delay)
    temporary.replace(target)


class HTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.scripts=[];self.current=None;self.links=[];self.text=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='script' and attrs.get('id')=='__NEXT_DATA__':self.current=[]
        if tag=='a' and attrs.get('href'):self.links.append(attrs['href'])
    def handle_endtag(self,tag):
        if tag=='script' and self.current is not None:
            self.scripts.append(''.join(self.current));self.current=None
    def handle_data(self,text):
        if self.current is not None:self.current.append(text)
        else:self.text.append(text)


def parse_html(content):
    parser=HTML();parser.feed(content.decode('utf-8-sig'));return parser


def next_data(content):
    parser=parse_html(content)
    if len(parser.scripts)!=1:raise ValueError('Expected one NextData record')
    return json.loads(parser.scripts[0])


def add_plan(url,role,scope,source='FAIRPRICE',markers='',kind='html',persist=True):
    """Stable URL identity; retain originals in a separate dated collection."""
    identifier=source+'_'+hashlib.sha256(url.encode()).hexdigest()[:16].upper()
    row=dict(asset_id=identifier,source_id=source,file_name='snapshot.'+kind,url=url,landing_url=url,
        kind=kind,required_markers=markers,user_agent='',role=role,scope=scope)
    if not persist:return row
    rows=shared.read_csv(PLAN) if PLAN.exists() else []
    existing=[r for r in rows if r['asset_id']==identifier]
    if existing:
        if any(existing[0][key]!=row[key] for key in ['url','source_id','kind','file_name']):
            raise ValueError('Conflicting planned asset identity')
        return existing[0]
    else:
        rows.append(row)
        PLAN.parent.mkdir(parents=True,exist_ok=True)
        temporary=PLAN.with_suffix('.csv.part');shared.write_csv(temporary,rows,PLAN_FIELDS);publish(temporary,PLAN)
    return row


def fetch(row):
    previous={r['asset_id']:r for r in shared.read_csv(MANIFEST)} if MANIFEST.exists() else {}
    result=snapshots.acquire_one(row,previous,RAW)
    previous[row['asset_id']]=result
    temporary=MANIFEST.with_suffix('.csv.part');shared.write_csv(temporary,list(previous.values()),snapshots.FIELDS);publish(temporary,MANIFEST)
    if result['status']!='acquired':return result,None
    path=ROOT/result['local_file']
    return result,path.read_bytes()


def fetch_batch(plan,workers=3):
    """Independent immutable files; one writer owns the acquisition manifest."""
    if len({r['asset_id'] for r in plan})!=len(plan):raise ValueError('Duplicate requested assets')
    previous={r['asset_id']:r for r in shared.read_csv(MANIFEST)} if MANIFEST.exists() else {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures={pool.submit(snapshots.acquire_one,row,previous,RAW):row for row in plan}
        for future in concurrent.futures.as_completed(futures):
            result=future.result();previous[result['asset_id']]=result
            temporary=MANIFEST.with_suffix('.csv.part');shared.write_csv(temporary,list(previous.values()),snapshots.FIELDS);publish(temporary,MANIFEST)
            yield result


def collection(payload):
    """Find only the product-collection response, not unrelated listing metadata."""
    data=payload.get('data',{})
    if 'product' in data:return data
    page=data.get('page') or payload.get('props',{}).get('pageProps',{}).get('data',{}).get('data',{}).get('page',{})
    found=[(l.get('value') or {}).get('collection') for l in page.get('layouts',[]) if l.get('name')=='ProductCollection']
    found=[c for c in found if isinstance(c,dict) and 'product' in c]
    if len(found)!=1:raise ValueError('Expected one product collection with pagination')
    return found[0]


def api_url(category,page):
    return 'https://website-api.omni.fairprice.com.sg/api/product/v2?'+urllib.parse.urlencode(
        dict(category=category,url=category,layoutType='GRID',page=page,orderType='DELIVERY',includeTagDetails='true'))


def enumerate_category(category):
    first=add_plan('https://www.fairprice.com.sg/category/'+category,'category_page',category)
    result,content=fetch(first)
    if content is None:raise ValueError(result['error'])
    c=collection(next_data(content));pagination=c['pagination']
    total=int(c['count']);pages=int(pagination['total_pages'])
    if pagination['page']!=1 or not 1<=pages<=100:raise ValueError('Unexpected category pagination')
    all_rows=[];evidence=[]
    for page in range(1,pages+1):
        if page==1:
            current=c;asset=first['asset_id']
        else:
            row=add_plan(api_url(category,page),'category_api_page',category,kind='dat')
            result,content=fetch(row)
            if content is None:raise ValueError(result['error'])
            payload=json.loads(content)
            if payload.get('code')!=200 or payload.get('status')!='SUCCESS':raise ValueError('Unsuccessful public catalogue API response')
            current=collection(payload);asset=row['asset_id']
        if int(current['count'])!=total or current['pagination']['page']!=page or current['pagination']['total_pages']!=pages:
            raise ValueError('Catalogue count/page drift; do not claim complete')
        products=current['product']
        evidence.append(dict(category=category,page=page,reported_count=total,total_pages=pages,returned_rows=len(products),asset_id=asset))
        all_rows.extend(dict(product=p,asset_id=asset,category=category,page=page) for p in products)
    ids=[str(r['product']['clientItemId']) for r in all_rows]
    if len(ids)!=total or len(set(ids))!=total:raise ValueError('Missing or duplicate catalogue identities')
    return all_rows,evidence


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url')
    parser.add_argument('--role',default='discovery')
    parser.add_argument('--scope',default='discovery')
    parser.add_argument('--source',default='FAIRPRICE')
    parser.add_argument('--kind',choices=['html','dat'],default='html')
    parser.add_argument('--assets',nargs='+')
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    if args.url:
        plan=[add_plan(args.url,args.role,args.scope,args.source,kind=args.kind,persist=not args.dry_run)]
    else:
        plan=shared.read_csv(PLAN)
        if args.assets:
            if set(args.assets)-{r['asset_id'] for r in plan}:parser.error('Unknown asset ID')
            plan=[r for r in plan if r['asset_id'] in args.assets]
    if args.dry_run:print(json.dumps({'assets':[r['asset_id'] for r in plan]}));return
    for row in plan:
        result,content=fetch(row)
        print(json.dumps({'asset_id':row['asset_id'],'status':result['status'],'error':result['error']}),flush=True)


if __name__=='__main__':main()
