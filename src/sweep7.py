"""Sweep 7: 2-coloured uniform rules (colours A,B, both of size i).
v_i=(a_i,b_i), a_i<=ca, b_i<=cb; optional ban on both colours at the same size; adjacency bans D1 subset
of {AA,AB,BA,BB} (X present at i and Y at i+1), distance-2 bans D2; optional total bound
(a_i+b_i+a_{i+1}+b_{i+1}<=L)."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
N = 120
KS = ['AA','AB','BA','BB']
def pres(v, X): return v[0] > 0 if X == 'A' else v[1] > 0
def make(ca, cb, same, D1, D2, L, init):
    allow = [[(a,b) for a in range(ca+1) for b in range(cb+1) if not (same and a and b)]]
    def chk(r, w):
        for k in D1:
            if pres(w[0], k[0]) and pres(w[1], k[1]): return False
        for k in D2:
            if pres(w[0], k[0]) and pres(w[2], k[1]): return False
        if L is not None and sum(w[0]) + sum(w[1]) > L: return False
        return True
    return dict(P=1, W=3, allow=allow, check=chk, init=((0,0), tuple(init)))
def subsets(S):
    return [c for k in range(len(S)+1) for c in itertools.combinations(S, k)]
def rules():
    out = []
    for ca, cb in [(1,1),(2,1),(2,2)]:
        for same in [0,1]:
            for D1 in subsets(KS):
                for D2 in subsets(KS):
                    for L in [None, 2, 3]:
                        if L == 3 and ca + cb <= 2 and not same: pass
                        for init in [(0,0),(1,0),(0,1),(1,1)]:
                            if same and init == (1,1): continue
                            out.append((ca,cb,same,D1,D2,L,init))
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
    out = '../data/sweep7.jsonl'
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
