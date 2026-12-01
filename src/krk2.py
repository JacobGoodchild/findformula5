"""Generalised KR template T(k,d,D,c): at most k parts in any d consecutive sizes (lambda_j - lambda_{j+k} >= d);
if a block of k consecutive parts lies within d-1 consecutive sizes {m..m+d-2} (i.e. f_m+...+f_{m+d-2} == k), then
the block sum k*m + sum_t t*f_{m+t} == c (mod D).  Period D in m. Init: fictitious f_{2-d..0} (all combos small)."""
import itertools, sys
from multiprocessing import Pool
from engine3 import gf
from engine import exponents
from census8 import period_mod_p
N = 180
def make(k, d, D, c, init):
    W = d
    def chk(r, w):
        f = [v[0] for v in w]
        if sum(f) > k: return False
        blk = f[:d-1]
        if sum(blk) == k and (k*r + sum(t*x for t, x in enumerate(blk)) - c) % D: return False
        return True
    return dict(P=D, W=W, allow=[[(x,) for x in range(k+1)]]*D, check=chk, init=tuple((x,) for x in init))
def job(a):
    k, d, D, c, init = a
    s = gf(make(k, d, D, c, init), N)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    from math import gcd
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g > 1: return None
    b = exponents(s); T = period_mod_p(b)
    if T: return (k, d, D, c, init, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items()))
if __name__ == '__main__':
    jobs = []
    for k in range(2, 7):
        for d in (3, 4):
            for D in (2, 3, 4, 5, 6):
                for c in range(D):
                    for init in itertools.product(range(min(k, 3)+1), repeat=d-1):
                        if sum(init) <= k: jobs.append((k, d, D, c, init))
    print('jobs', len(jobs), flush=True)
    seen = set()
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=4):
            if r:
                key = (r[0], r[1], r[2], r[5], tuple(r[6]))
                if key not in seen:
                    seen.add(key); print(r, flush=True)
    print('finished', flush=True)
