import sys, time
from sweep5 import make
from engine3 import gf
def prod(res, M, N):
    a = [1] + [0]*N
    for n in range(1, N+1):
        if n % M in res:
            for k in range(n, N+1): a[k] += a[k-n]
    return a
N = int(sys.argv[1])
for init, res in [((0,1), {1,3,4,6,8,9,11}), ((0,3), {3,4,5,6,7,8,9})]:
    t = time.time()
    s = gf(make(3,4,3,((1,2),(2,1)),((1,3),(3,1)),init), N, exact=True)
    p = prod(res, 12, N)
    ok = all(int(s[i]) == p[i] for i in range(N+1))
    print('init', init, 'N', N, 'EXACT MATCH' if ok else 'MISMATCH', 'coef[N]=', p[N], round(time.time()-t,1), 's', flush=True)
