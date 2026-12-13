import argparse,hashlib,heapq,json,math
from pathlib import Path
from reference import measure
ROOT=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',default='results/first');args=ap.parse_args();out=ROOT/args.out;complete=json.loads((out/'COMPLETE.json').read_text())
 for name,sha in complete['files'].items():assert hashlib.sha256((out/name).read_bytes()).hexdigest()==sha,name
 data=json.loads((ROOT/'inputs/released-graph.json').read_text());v=[tuple(round(z*1000000) for z in p) for p in data['vertices']];polys=[[tuple(round(z*1000000) for z in p) for p in poly] for poly in data['polygons']];segs=[(p[i],p[(i+1)%len(p)]) for p in polys for i in range(len(p))];flat=[p for poly in polys for p in poly];diagonal=math.hypot(max(p[0] for p in flat)-min(p[0] for p in flat),max(p[1] for p in flat)-min(p[1] for p in flat));saved=json.loads((out/'edges.json').read_text());assert abs(saved['diagonal_integer_units']-diagonal)<1e-6
 ref=[]
 for i,e in enumerate(data['edges']):
  endpoint,blocked,d=measure(v[e['u']],v[e['v']],polys,segs,diagonal);s=saved['measurements'][i];assert s['endpoint_blocked']==endpoint and s['segment_blocked']==blocked,(i,'topology');assert abs(s['clearance']-d)<=1e-9,(i,'distance');ref.append((endpoint,blocked,d))
  if len(ref)%500==0:print('Reference edges',len(ref),flush=True)
 routes=0;ambiguities=0
 for margin in [.0005,.001,.0025]:
  for arm in ['released','endpoint','segment','clearance']:
   adj={}
   for i,(e,(inside,blocked,d)) in enumerate(zip(data['edges'],ref)):
    permit=arm=='released' or (arm=='endpoint' and not inside) or (arm=='segment' and not blocked and d>1e-10) or (arm=='clearance' and not blocked and d>margin+1e-10)
    if permit:
     u,w=e['u'],e['v'];cost=math.hypot(v[u][0]-v[w][0],v[u][1]-v[w][1])/diagonal;adj.setdefault(u,[]).append((w,cost,i));adj.setdefault(w,[]).append((u,cost,i))
   for q in data['queries']:
    result=json.loads((out/'queries'/f'{q["id"]}.json').read_text());assert result['query']==q;r=result['results'][str(margin)][arm];best={q['start']:0.};todo=[(0.,q['start'])];settled=set()
    while todo:
     cost,u=heapq.heappop(todo)
     if u in settled:continue
     settled.add(u)
     if u==q['goal']:break
     for w,length,index in adj.get(u,[]):
      candidate=cost+length
      if candidate<best.get(w,math.inf):best[w]=candidate;heapq.heappush(todo,(candidate,w))
    reachable=q['goal'] in settled;assert (r['status']=='returned')==reachable,(q['id'],margin,arm,'availability')
    if reachable:
     assert r['vertices'][0]==q['start'] and r['vertices'][-1]==q['goal'];assert len(r['edge_indices'])+1==len(r['vertices']);length=0.
     for u,w,i in zip(r['vertices'],r['vertices'][1:],r['edge_indices']):
      e=data['edges'][i];assert {u,w}=={e['u'],e['v']};assert any(t==w and ix==i for t,c,ix in adj[u]);length+=math.dist(v[u],v[w])/diagonal
     assert abs(length-r['normalized_length'])<1e-9 and abs(length-best[q['goal']])<1e-9
     d=min(ref[i][2] for i in r['edge_indices']);assert abs(d-r['minimum_clearance'])<1e-9;assert r['violates_margin']==(d<margin-1e-9);assert r['ambiguous_margin']==(abs(d-margin)<=1e-9);ambiguities+=r['ambiguous_margin']
    routes+=1
 report={'status':'passed','edges':len(ref),'route_records':routes,'ambiguous_route_margin_records':ambiguities,'reference':'independent parity,parametric rational intersection,Fraction squared distance,separate shortest path','imports_execution_geometry_or_routes':False}
 (out/'independent-check.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
