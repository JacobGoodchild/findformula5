from engine2 import gf
from engine import exponents, find_period, describe_product
N=200
# KR I1: allow f<=2 if m%3==0 else <=1 ; f_m+f_{m+1}<=1 unless m%3==1 ; f_m+f_{m+1}+f_{m+2}<=2
cons=[]
for r in range(3):
    L=[((1,1,1),2)]
    if r!=1: L.append(((1,1,0),1,'ind'))
    cons.append(L)
KR1=dict(P=3,W=3,cons=cons,allow=[(0,1,2),(0,1),(0,1)],init=(0,0))
s=gf(KR1,N); b=exponents(s); T=find_period(b); print(T, describe_product(b,T) if T else b[:30])
