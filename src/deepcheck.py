"""Deep check of a sweep5 rule: compare GF to the claimed product mod a prime, to order N."""
import sys, json, time
import numpy as np
from sweep5 import make
from engine3 import gf, PR
def product_series(M, res, N):
    # prod over n>=1, n mod M in res of 1/(1-q^n)  (mod PR)
    a = np.zeros(N+1, dtype=np.int64); a[0]=1
    for n in range(1, N+1):
        if n % M in res:
            for k in range(n, N+1):
                a[k] = (a[k] + a[k-n]) % PR
    return a
if __name__ == '__main__':
    spec = json.loads(sys.argv[1]); M = int(sys.argv[2]); res = set(json.loads(sys.argv[3])); N = int(sys.argv[4])
    t=time.time()
    s = gf(make(*spec), N)
    p = product_series(M, res, N)
    bad = [i for i in range(N+1) if s[i] != p[i]]
    print('spec',spec,'M',M,'res',sorted(res),'N',N,'MATCH' if not bad else f'MISMATCH first at {bad[0]}', round(time.time()-t,1),'s')
