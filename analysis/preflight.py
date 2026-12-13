from geometry import inside,intersects,point_distance2,edge_measure
square=[(0,0),(10,0),(10,10),(0,10)];segments=list(zip(square,square[1:]+square[:1]))
assert inside((5,5),square) and inside((0,5),square) and not inside((-1,5),square)
assert intersects((-1,5),(11,5),(0,0),(0,10))
assert intersects((-1,0),(11,0),(0,0),(10,0))
assert intersects((0,0),(0,0),(-1,0),(1,0))
assert not intersects((-1,-1),(-2,-2),(0,0),(10,0))
assert point_distance2((5,5),(0,0),(10,0))==25
assert edge_measure((-1,5),(11,5),[square],segments,10)['segment_blocked']
assert not edge_measure((-1,-1),(11,-1),[square],segments,10)['segment_blocked']
print('Authored topology and distance preflight passed; no cohort loaded')

from reference import measure
from routes import shortest
concave=[(0,0),(10,0),(10,4),(4,4),(4,10),(0,10)]
assert inside((2,8),concave) and not inside((8,8),concave)
for a,b in [((-1,5),(11,5)),((-1,-1),(11,-1)),((0,0),(0,0)),((5,5),(6,6))]:
 first=edge_measure(a,b,[square],segments,10);second=measure(a,b,[square],segments,10)
 assert first['endpoint_blocked']==second[0] and first['segment_blocked']==second[1] and abs(first['clearance']-second[2])<1e-12
vertices=[(0,0),(1,0),(0,1),(1,1)];edges=[{'u':0,'v':1},{'u':1,'v':3},{'u':0,'v':2},{'u':2,'v':3}]
measures=[{'endpoint_blocked':False,'segment_blocked':False,'clearance':d} for d in [.01,.01,1.,1.]]
r=shortest(vertices,edges,measures,{'start':0,'goal':3},'clearance',.1,1.)
assert r['vertices']==[0,2,3]
print('Concave,independentgeometryandalternative-routepreflightpassed;no cohortloaded')
