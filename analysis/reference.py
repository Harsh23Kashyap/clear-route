"""Independent parity/topology and rational distance; no execution imports."""
from fractions import Fraction
import math

def boundary(p,a,b):
 return (p[0]-a[0])*(b[1]-a[1])==(p[1]-a[1])*(b[0]-a[0]) and (p[0]-a[0])*(p[0]-b[0])+(p[1]-a[1])*(p[1]-b[1])<=0

def parity(p,poly):
 odd=False
 for i,a in enumerate(poly):
  b=poly[(i+1)%len(poly)]
  if boundary(p,a,b):return True
  if (a[1]>p[1])!=(b[1]>p[1]):
   hit=Fraction(a[0])+Fraction((p[1]-a[1])*(b[0]-a[0]),b[1]-a[1])
   if hit>p[0]:odd=not odd
 return odd

def intersects(a,b,c,d):
 if max(a[0],b[0])<min(c[0],d[0]) or max(c[0],d[0])<min(a[0],b[0]) or max(a[1],b[1])<min(c[1],d[1]) or max(c[1],d[1])<min(a[1],b[1]):return False
 rx,ry=b[0]-a[0],b[1]-a[1];sx,sy=d[0]-c[0],d[1]-c[1];dx,dy=c[0]-a[0],c[1]-a[1];den=rx*sy-ry*sx
 if den:
  t=Fraction(dx*sy-dy*sx,den);u=Fraction(dx*ry-dy*rx,den);return 0<=t<=1 and 0<=u<=1
 return boundary(a,c,d) or boundary(b,c,d) or boundary(c,a,b) or boundary(d,a,b)

def squared(p,a,b):
 dx,dy=b[0]-a[0],b[1]-a[1];den=dx*dx+dy*dy;num=(p[0]-a[0])*dx+(p[1]-a[1])*dy
 if not den or num<=0:return Fraction((p[0]-a[0])**2+(p[1]-a[1])**2)
 if num>=den:return Fraction((p[0]-b[0])**2+(p[1]-b[1])**2)
 return Fraction((p[0]-a[0])**2+(p[1]-a[1])**2)-Fraction(num*num,den)

def measure(a,b,polys,segments,diagonal):
 endpoint=any(parity(a,p) or parity(b,p) for p in polys)
 if endpoint:return True,True,0.
 best=None
 for c,d in segments:
  dx=max(min(a[0],b[0])-max(c[0],d[0]),min(c[0],d[0])-max(a[0],b[0]),0);dy=max(min(a[1],b[1])-max(c[1],d[1]),min(c[1],d[1])-max(a[1],b[1]),0)
  if best is not None and (dx*dx+dy*dy)*best.denominator>best.numerator:continue
  if intersects(a,b,c,d):return False,True,0.
  for p,x,y in [(a,c,d),(b,c,d),(c,a,b),(d,a,b)]:
   value=squared(p,x,y)
   if best is None or value<best:best=value
 return False,False,math.sqrt(float(best))/diagonal
