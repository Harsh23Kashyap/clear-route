"""Parse released files using statically verified legacy indexing; no geometry scoring."""
from pathlib import Path
import hashlib,json,collections
ROOT=Path(__file__).resolve().parents[1]
def main():
 blocks=[];block=[]
 for line in (ROOT/'sources/map.dat').read_text().splitlines()+['']:
  if line.strip():block.append([float(v) for v in line.split()])
  elif block:
   if block[0]==block[-1]:block.pop()
   assert len(block)>=3;blocks.append(block);block=[]
 vertices=[];edges=[]
 for line in (ROOT/'sources/voronoi.dat').read_text().splitlines():
  v=line.split()
  if v[0]=='v':vertices.append([float(v[1]),float(v[2])])
  elif v[0]=='e':edges.append({'id':int(v[1]),'u':int(v[2]),'v':int(v[3])})
  else:raise ValueError('unknown record')
 assert len(vertices)==8710 and len(edges)==3764 and len(blocks)==28
 adj=collections.defaultdict(set)
 for e in edges:
  assert 0<=e['u']<len(vertices) and 0<=e['v']<len(vertices)
  adj[e['u']].add(e['v']);adj[e['v']].add(e['u'])
 unseen=set(adj);components=[]
 while unseen:
  todo=[min(unseen)];found=set(todo)
  for v in todo:
   for w in sorted(adj[v]):
    if w not in found:found.add(w);todo.append(w)
  unseen-=found;components.append(sorted(found))
 largest=max(components,key=lambda c:(len(c),-c[0]));order=sorted(largest,key=lambda i:hashlib.sha256(f'route-v1|{i}'.encode()).hexdigest());assert len(order)>=512
 queries=[{'id':f'route-{i:03d}','start':order[2*i],'goal':order[2*i+1]} for i in range(256)]
 data={'polygons':blocks,'vertices':vertices,'edges':edges,'queries':queries,'selection':'256disjoint node pairs hashselected fromlargest released-graphcomponent beforegeometric scoring','normalization':'allmapcoordinateboundingboxdiagonal; no physicalunitsinferred','component_sizes':sorted([len(c) for c in components],reverse=True)}
 (ROOT/'inputs/released-graph.json').write_text(json.dumps(data,separators=(',',':'))+'\n');print({'vertices':len(vertices),'edges':len(edges),'polygons':len(blocks),'largest_component':len(largest),'queries':len(queries)})
if __name__=='__main__':main()
