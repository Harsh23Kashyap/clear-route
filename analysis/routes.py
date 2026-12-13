import heapq,math
MARGINS=[.0005,.001,.0025];GUARD=1e-10

def allowed(arm,measure,margin):
 if arm=='released':return True
 if arm=='endpoint':return not measure['endpoint_blocked']
 if arm=='segment':return not measure['segment_blocked'] and measure['clearance']>GUARD
 return not measure['segment_blocked'] and measure['clearance']>margin+GUARD

def shortest(vertices,edges,measurements,query,arm,margin,diagonal):
 adj={}
 for i,e in enumerate(edges):
  if allowed(arm,measurements[i],margin):
   u,v=e['u'],e['v'];cost=math.dist(vertices[u],vertices[v])/diagonal
   adj.setdefault(u,[]).append((v,cost,i));adj.setdefault(v,[]).append((u,cost,i))
 start,goal=query['start'],query['goal'];dist={start:0.};parent={};heap=[(0.,start)]
 while heap:
  value,u=heapq.heappop(heap)
  if value!=dist[u]:continue
  if u==goal:break
  for v,cost,index in sorted(adj.get(u,[])):
   nxt=value+cost
   if nxt<dist.get(v,float('inf')):dist[v]=nxt;parent[v]=(u,index);heapq.heappush(heap,(nxt,v))
 if goal not in dist:return {'status':'unavailable'}
 nodes=[goal];path=[]
 while nodes[-1]!=start:
  u,index=parent[nodes[-1]];path.append(index);nodes.append(u)
 path.reverse();nodes.reverse();clearance=min(measurements[i]['clearance'] for i in path)
 return {'status':'returned','vertices':nodes,'edge_indices':path,'normalized_length':dist[goal],'minimum_clearance':clearance,'violates_margin':clearance<margin-1e-9,'ambiguous_margin':abs(clearance-margin)<=1e-9}
