"""Sweep 7b: 2-colour, caps 1, W=4: bans D1,D2,D3 subsets of {AA,AB,BA,BB} at distances 1,2,3; optional same-size ban.
init: fictitious kinds at 0 (and at -1)."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
N = 120
KS = ['AA','AB','BA','BB']
def pres(v, X): return v[0] > 0 if X == 'A' else v[1] > 0
def make(same, D1, D2, D3, init0, initm1):
    allow = [[(a,b) for a in (0,1) for b in (0,1) if not (same and a and b)]]
    def chk(r, w):
        for d, D in ((1,D1),(2,D2),(3,D3)):
            for k in D:
                if pres(w[0], k[0]) and pres(w[d], k[1]): return False
        return True
    return dict(P=1, W=4, allow=allow, check=chk, init=((0,0), tuple(initm1), tuple(init0)))
def subsets(S): return [c for k in range(len(S)+1) for c in itertools.combinations(S, k)]
def rules():
    out = []
    for same in [0,1]:
        for D1 in subsets(KS):
            for D2 in subsets(KS):
                for D3 in subsets(KS):
                    for init0 in [(0,0),(1,0),(0,1),(1,1)]:
                        for initm1 in [(0,0),(1,0),(0,1)]:
                            if same and init0 == (1,1): continue
                            out.append((same, D1, D2, D3, init0, initm1))
    return out
def work(spec):
    s = gf(make(*spec), N)
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g != 1 or s[0] != 1: return None
    b = exponents(s)
    if b is None: return None
    T = find_period(b, maxper=N//3)
    if T is None: return None
    return dict(spec=spec, T=T, prod=describe_product(b, T), h=hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12])
if __name__ == '__main__':
    out = '../data/sweep7b.jsonl'
    rs = rules(); print('rules', len(rs), flush=True)
    done = int(open(out + '.progress').read()) if os.path.exists(out + '.progress') else 0
    CH = 4000
    with Pool(4) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=10)
            with open(out, 'a') as f:
                for r in res:
                    if r: f.write(json.dumps(r) + '\n')
            open(out + '.progress', 'w').write(str(st + CH))
            print('done', st + CH, flush=True)
