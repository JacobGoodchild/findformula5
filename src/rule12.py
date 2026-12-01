from sweep5 import make
from engine3 import gf
from engine import exponents_exact, find_period, describe_product
import sys, time
N=int(sys.argv[1]) if len(sys.argv)>1 else 400
for init in [(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2),(1,3),(3,0)]:
    if sum(init)>4: continue
    t=time.time()
    s=gf(make(3,4,3,((1,2),(2,1)),((1,3),(3,1)),init),N,exact=True)
    b=exponents_exact(s); T=find_period(b, maxper=N//3)
    print(init, T, describe_product(b,T) if T else b[1:25], round(time.time()-t,1), flush=True)
