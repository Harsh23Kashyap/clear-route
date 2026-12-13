import argparse,hashlib,json,math
from pathlib import Path
from geometry import point,edge_measure
from routes import shortest,MARGINS
ROOT=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',default='results/first');args=ap.parse_args();out=ROOT/args.out
 if out.exists():raise SystemExit('Output exists; refusing overwrite')
 for name,sha in json.loads((ROOT/'INPUT_FREEZE.json').read_text())['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
 data=json.loads((ROOT/'inputs/released-graph.json').read_text());vertices=[point(p) for p in data['vertices']];polys=[[point(p) for p in poly] for poly in data['polygons']];segments=[(a,b) for p in polys for a,b in zip(p,p[1:]+p[:1])];xs=[p[0] for poly in polys for p in poly];ys=[p[1] for poly in polys for p in poly];diagonal=math.hypot(max(xs)-min(xs),max(ys)-min(ys));out.mkdir(parents=True);(out/'queries').mkdir()
 try:
  measured=[]
  for index,e in enumerate(data['edges']):
   measured.append(edge_measure(vertices[e['u']],vertices[e['v']],polys,segments,diagonal))
   if len(measured)%500==0:print('Measured edges',len(measured),flush=True)
  (out/'edges.json').write_text(json.dumps({'diagonal_integer_units':diagonal,'measurements':measured},sort_keys=True,separators=(',',':'))+'\n');files=['edges.json']
  for q in data['queries']:
   results={}
   for margin in MARGINS:
    results[str(margin)]={arm:shortest(vertices,data['edges'],measured,q,arm,margin,diagonal) for arm in ['released','endpoint','segment','clearance']}
   f=out/'queries'/f'{q["id"]}.json';f.write_text(json.dumps({'query':q,'results':results},sort_keys=True,separators=(',',':'))+'\n');files.append(str(f.relative_to(out)))
  (out/'COMPLETE.json').write_text(json.dumps({'status':'complete','queries':len(data['queries']),'files':{p:hashlib.sha256((out/p).read_bytes()).hexdigest() for p in files}},indent=2)+'\n');print('Terminal complete',len(data['queries']),flush=True)
 except Exception as e:(out/'FAILURE.json').write_text(json.dumps({'error':repr(e)},indent=2)+'\n');raise
if __name__=='__main__':main()
