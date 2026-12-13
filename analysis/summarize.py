"""Registered finite-cohort counts; requires independent validation."""
import json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'results/first'
assert json.loads((out/'independent-check.json').read_text())['status']=='passed'
data=json.loads((ROOT/'inputs/released-graph.json').read_text());rows=[json.loads((out/'queries'/f'{q["id"]}.json').read_text()) for q in data['queries']];edges=json.loads((out/'edges.json').read_text())['measurements']
def pct(values,p):
 if not values:return None
 v=sorted(values);z=(len(v)-1)*p;i=int(z);return v[i]+(z-i)*(v[min(i+1,len(v)-1)]-v[i])
conditions={}
for margin in ['0.0005','0.001','0.0025']:
 arms={}
 for arm in ['released','endpoint','segment','clearance']:
  returned=[r['results'][margin][arm] for r in rows if r['results'][margin][arm]['status']=='returned'];bad=[r['query']['id'] for r in rows if r['results'][margin][arm].get('violates_margin',False)]
  arms[arm]={'returned':len(returned),'unavailable':len(rows)-len(returned),'violating_margin':len(bad),'ambiguous_margin':sum(r['ambiguous_margin'] for r in returned),'violating_query_ids':bad,'normalized_length_median':pct([r['normalized_length'] for r in returned],.5),'normalized_length_p95':pct([r['normalized_length'] for r in returned],.95)}
 paired=[]
 for r in rows:
  a,b=r['results'][margin]['clearance'],r['results'][margin]['segment']
  if a['status']==b['status']=='returned':paired.append(a['normalized_length']-b['normalized_length'])
 counts={'released':len(edges),'endpoint':sum(not e['endpoint_blocked'] for e in edges),'segment':sum(not e['segment_blocked'] and e['clearance']>1e-10 for e in edges),'clearance':sum(not e['segment_blocked'] and e['clearance']>float(margin)+1e-10 for e in edges)}
 conditions[margin]={'retained_edges':counts,'arms':arms,'paired_available_clearance_and_segment':len(paired),'candidate_minus_segment_length_mean':sum(paired)/len(paired) if paired else None,'candidate_minus_segment_length_median':pct(paired,.5),'candidate_minus_segment_length_p95':pct(paired,.95),'edge_near_margin_or_guard':sum(any(abs(e['clearance']-t)<=1e-9 for t in [float(margin),1e-10,float(margin)+1e-10]) for e in edges)}
result={'queries':len(rows),'edges':len(edges),'conditions':conditions,'primary':conditions['0.001'],'interpretation':'Finite census on one historic released graph; no statistical generalization or physical safety certification','source':'Author map and graph, no Java runtime reproduction','known_method':'Configuration-space clearance is established geometry; no novel algorithm claim'}
(out/'summary-complete.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result['primary'],indent=2))
