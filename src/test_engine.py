from engine import *
import time
N=200
inf=None
ALL=tuple(range(0,N+1))
# Rogers-Ramanujan 1: f_i<=1? AG k=2: f_i+f_{i+1}<=1 ; f_0 fictitious=0
RR1=dict(P=1,W=2,win=[((1,1),1)],allow=[(0,1)],init=(0,))
RR2=dict(P=1,W=2,win=[((1,1),1)],allow=[(0,1)],init=(1,))
AG3=dict(P=1,W=2,win=[((1,1),2)],allow=[(0,1,2)],init=(0,))
GG=dict(P=2,W=3,win=[((1,1,1),1),((1,1,0),1)],allow=[(0,1),(0,1)],init=(0,0))
for name,R in [('RR1',RR1),('RR2',RR2),('AG3 i=3',AG3),('GG1',GG)]:
    t=time.time(); s=gf_rule(R,N); b=exponents(s); T=find_period(b)
    print(name, round(time.time()-t,2), T, describe_product(b,T) if T else b[:20])
