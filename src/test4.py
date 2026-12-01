from engine3 import gf
from engine import exponents, find_period, describe_product
import time
N=200
# KR I1 in engine3 with 1-colour vectors
def chk(r, w):
    f=[v[0] for v in w]
    if sum(f)>2: return False
    if r!=1 and f[0]>0 and f[1]>0: return False
    return True
allow=[[(0,),(1,),(2,)],[(0,),(1,)],[(0,),(1,)]]
R=dict(P=3,W=3,allow=allow,check=chk,init=((0,),(0,)))
t=time.time(); s=gf(R,N); b=exponents(s); T=find_period(b); print(time.time()-t, T, describe_product(b,T))
# Lovejoy overpartition RR?: overpartitions with lambda_j - lambda_{j+1} >= 1 + [lambda_{j+1} overlined]? test: distinct... just print
