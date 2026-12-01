"""Parity analogues of Kanade-Russell: KR template (k,c,init) [period 3] + frequency restriction by part parity."""
import itertools, json
from multiprocessing import Pool
from engine3 import gf
from engine import exponents
from census8 import period_mod_p
N = 200
def freqset(opt, k):
    return {'all': list(range(k+1)), 'even': [f for f in range(k+1) if f % 2 == 0], 'le1': [0, 1], 'zero': [0],
            'odd0': [f for f in range(k+1) if f == 0 or f % 2 == 1]}[opt]
def make(k, c, init, oo, eo):
    def chk(r, w):
        f0, f1, f2 = w[0][0], w[1][0], w[2][0]
        if f0 + f1 + f2 > k: return False
        if f0 + f1 == k and (k*(r % 3) + f1 - c) % 3: return False
        return True
    allow = [[(x,) for x in freqset(oo if r % 2 else eo, k)] for r in range(6)]
    return dict(P=6, W=3, allow=allow, check=chk, init=((init[0],), (init[1],)))
def job(a):
    k, c, init, oo, eo = a
    s = gf(make(k, c, init, oo, eo), N)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    from math import gcd
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g > 1: return None
    b = exponents(s); T = period_mod_p(b)
    if T: return (k, c, init, oo, eo, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items()))
if __name__ == '__main__':
    opts = ['all', 'even', 'le1', 'zero', 'odd0']
    jobs = []
    for k in (2, 3):
        for c in range(3):
            for init in itertools.product(range(k+1), repeat=2):
                if sum(init) > k: continue
                for oo, eo in itertools.product(opts, repeat=2):
                    if (oo, eo) == ('all', 'all') or (oo == 'zero' and eo == 'zero'): continue
                    jobs.append((k, c, init, oo, eo))
    print('jobs', len(jobs), flush=True)
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=4):
            if r: print(r, flush=True)
    print('finished', flush=True)
