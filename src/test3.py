from engine2 import gf
from engine import exponents, find_period, describe_product
N=200
cons=[[((1,1,1),3),((1,2,0),0,'ge')]]
for init in [(0,1),(0,0),(0,2),(1,1)]:
    R=dict(P=1,W=3,cons=cons,allow=[(0,1,2)],init=init)
    s=gf(R,N); b=exponents(s); T=find_period(b); print(init,T, describe_product(b,T) if T else b[:30])
