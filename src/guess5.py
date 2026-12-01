import itertools
from sweep5 import make, antichains
from engine3 import gf
from engine import exponents, find_period, describe_product
N=150
A=antichains(4)
# symmetric antichains only
sym=[S for S in A if set(S)==set((b,a) for a,b in S)]
print(len(A), len(sym))
for K in [5,6]:
  for c in [3,4]:
    for U1 in [S for S in sym if all(max(p)<=c for p in S)]:
      for U2 in [S for S in sym if all(max(p)<=c for p in S)]:
        for init in itertools.product(range(c+1),repeat=2):
          if sum(init)>K: continue
          s=gf(make(3,K,c,U1,U2,init),N); b=exponents(s)
          if b is None: continue
          T=find_period(b,maxper=50)
          if T and T>7: print(K,c,U1,U2,init,T,sorted(describe_product(b,T).items()),flush=True)
