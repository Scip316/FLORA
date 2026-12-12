from pathlib import Path
import argparse,csv,hashlib,json


def main():
    ROOT=Path(__file__).resolve().parents[2]
    parser=argparse.ArgumentParser(description='Create byte-verified snapshots for evidence validation on another local disk')
    parser.add_argument('destination',type=Path)
    TARGET=parser.parse_args().destination.resolve()
    assert not TARGET.exists(),'Preserve existing snapshot'
    TARGET.mkdir()
    paths=set()
    for owner in ['linked_databases','product_reaction_database']:
     for namespace in ['', 'sample']:
      base=ROOT/'data/derived/T1'/owner/namespace
      summary=json.loads((base/'summary.json').read_text(encoding='utf-8'))
      paths.add((base/'summary.json').relative_to(ROOT).as_posix())
      paths.add(summary['database'])
      if owner=='linked_databases':
       paths.update((base/(n+'.csv')).relative_to(ROOT).as_posix() for n in summary['rows'])
      else:paths.update(summary['export_paths'].values())
    for relative in ['research notes/acquisition/linked_database_source_plan.csv','research notes/acquisition/linked_database_source_manifest.csv','EDA/metadata/toxicology_extension_baseline_2026-12-12.json','EDA/metadata/toxicology_extension_scope_correction_2026-12-12.json']:
     paths.add(relative)
    with (ROOT/'research notes/acquisition/linked_database_source_manifest.csv').open(encoding='utf-8-sig',newline='') as f:
     assets=list(csv.DictReader(f))
    paths.update(r['local_file'] for r in assets)
    expected={r['local_file']:r['sha256'] for r in assets}
    manifest=[]
    for i,relative in enumerate(sorted(paths),1):
     src=ROOT/relative;dst=TARGET/relative
     assert src.resolve().is_relative_to(ROOT.resolve())
     assert dst.resolve().is_relative_to(TARGET.resolve())
     dst.parent.mkdir(parents=True,exist_ok=True)
     before=src.stat();h=hashlib.sha256()
     with src.open('rb') as a,dst.open('wb') as b:
      while chunk:=a.read(1024*1024):h.update(chunk);b.write(chunk)
     after=src.stat()
     assert (before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns),relative
     value=h.hexdigest()
     if relative in expected:assert value==expected[relative],relative
     assert hashlib.sha256(dst.read_bytes()).hexdigest()==value,relative
     manifest.append({'path':relative,'sha256':value,'bytes':before.st_size,'source_mtime_ns':before.st_mtime_ns})
     if i%25==0:print('Verified copied files',i,'of',len(paths),flush=True)
    proof={'source_project':str(ROOT),'snapshot_root':str(TARGET),'files':manifest}
    (TARGET/'snapshot_proof.json').write_text(json.dumps(proof,indent=2),encoding='utf-8')
    print('Complete byte-verified audit snapshot:',len(manifest),'files',str(TARGET),flush=True)


if __name__ == '__main__':
    main()
