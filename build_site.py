import gzip,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent;dest=ROOT/'website';(dest/'data').mkdir(exist_ok=True)
def save(name,obj):(dest/name).write_bytes(gzip.compress((json.dumps(obj,separators=(',',':'))+'\n').encode(),mtime=0))
graph=json.loads((ROOT/'inputs/released-graph.json').read_text());measure=json.loads((ROOT/'results/first/edges.json').read_text());summary=json.loads((ROOT/'results/first/summary-complete.json').read_text());save('data/map.json.gz',{'graph':graph,'geometry':measure,'witness':json.loads((ROOT/'sources/blocked-edge-explanation.json').read_text())})
index=[]
for start in range(0,256,16):
 rows={}
 for q in graph['queries'][start:start+16]:
  r=json.loads((ROOT/'results/first/queries'/f'{q["id"]}.json').read_text());rows[q['id']]=r;index.append({**q,'bundle':start//16,'status':{m:r['results'][m]['clearance']['status'] for m in r['results']}})
 save(f'data/{start//16}.json.gz',rows)
(dest/'study.json').write_text(json.dumps({'queries':index,'summary':summary,'source_revision':'c15e0a1','scope':'Historic released campus graph; unknown physical units; recorded geometric review, not robot safety certification'},separators=(',',':'))+'\n')
manifest={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(dest.rglob('*')) if p.is_file()};(ROOT/'WEBSITE_RELEASE.json').write_text(json.dumps(manifest,indent=2)+'\n');print(len(manifest),'runtimefiles',sum(p.stat().st_size for p in dest.rglob('*') if p.is_file()),'bytes')
