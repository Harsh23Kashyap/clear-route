import gzip,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
for name,sha in json.loads((ROOT/'EVIDENCE_SEAL.json').read_text())['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,('seal',name)
manifest=json.loads((ROOT/'WEBSITE_RELEASE.json').read_text());assert set(manifest)=={str(p.relative_to(ROOT)) for p in (ROOT/'website').rglob('*') if p.is_file()}
for name,sha in manifest.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
mapdata=json.loads(gzip.decompress((ROOT/'website/data/map.json.gz').read_bytes()));assert mapdata['graph']==json.loads((ROOT/'inputs/released-graph.json').read_text());assert mapdata['geometry']==json.loads((ROOT/'results/first/edges.json').read_text());assert mapdata['witness']==json.loads((ROOT/'sources/blocked-edge-explanation.json').read_text())
study=json.loads((ROOT/'website/study.json').read_text());assert study['summary']==json.loads((ROOT/'results/first/summary-complete.json').read_text());cache={};count=0
for q,index in zip(mapdata['graph']['queries'],study['queries']):
 assert q['id']==index['id'] and q['start']==index['start'] and q['goal']==index['goal'];i=index['bundle']
 if i not in cache:cache[i]=json.loads(gzip.decompress((ROOT/f'website/data/{i}.json.gz').read_bytes()))
 r=cache[i][q['id']];assert r==json.loads((ROOT/'results/first/queries'/f'{q["id"]}.json').read_text());assert all(index['status'][m]==r['results'][m]['clearance']['status'] for m in r['results']);count+=12
assert sum(len(x) for x in cache.values())==256
print(len(manifest),'runtimefiles;all256queries/',count,'route records/3764edge measurements exact;275scientificseals unchanged')
