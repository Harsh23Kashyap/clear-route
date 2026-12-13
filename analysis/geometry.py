"""Exact integer topology; floating segment-distance measurements."""
import math
SCALE=1_000_000

def point(p):return tuple(round(v*SCALE) for v in p)
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def on(a,b,p):return cross(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
def intersects(a,b,c,d):
 u,v,w,z=cross(a,b,c),cross(a,b,d),cross(c,d,a),cross(c,d,b)
 return (u*v<0 and w*z<0) or (u==0 and on(a,b,c)) or (v==0 and on(a,b,d)) or (w==0 and on(c,d,a)) or (z==0 and on(c,d,b))
def inside(p,poly):
 winding=0
 for a,b in zip(poly,poly[1:]+poly[:1]):
  if on(a,b,p):return True
  if a[1]<=p[1]<b[1] and cross(a,b,p)>0:winding+=1
  elif b[1]<=p[1]<a[1] and cross(a,b,p)<0:winding-=1
 return winding!=0

def point_distance2(p,a,b):
 dx,dy=b[0]-a[0],b[1]-a[1];den=dx*dx+dy*dy
 t=max(0.,min(1.,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/den)) if den else 0.
 return (p[0]-a[0]-t*dx)**2+(p[1]-a[1]-t*dy)**2

def edge_measure(a,b,polys,segments,diagonal):
 endpoint=any(inside(a,p) or inside(b,p) for p in polys)
 if endpoint:return {'endpoint_blocked':True,'segment_blocked':True,'clearance':0.}
 best=float('inf');blocked=False
 for c,d in segments:
  if intersects(a,b,c,d):blocked=True;best=0.;break
  # Cheap axis-aligned lower bound is only a pruning bound, never a collision decision.
  dx=max(min(a[0],b[0])-max(c[0],d[0]),min(c[0],d[0])-max(a[0],b[0]),0)
  dy=max(min(a[1],b[1])-max(c[1],d[1]),min(c[1],d[1])-max(a[1],b[1]),0)
  if dx*dx+dy*dy>best:continue
  best=min(best,point_distance2(a,c,d),point_distance2(b,c,d),point_distance2(c,a,b),point_distance2(d,a,b))
 return {'endpoint_blocked':False,'segment_blocked':blocked,'clearance':math.sqrt(best)/diagonal}
