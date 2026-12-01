"""Sweep 6 (uniform, P=1, W=4): cap c<=3, upward-closed bans U1,U2,U3 on (f_m,f_{m+d}) for d=1,2,3.
Fictitious init (f_{-2},f_{-1},f_0)."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
from sweep5 import antichains
N = 120
def make(c, U1, U2, U3, init):
    def chk(r, w):
        f = [v[0] for v in w]
        for d, U in ((1,U1),(2,U2),(3,U3)):
            for a, b in U:
                if f[0] >= a and f[d] >= b: return False
        return True
    return dict(P=1, W=4, allow=[[(k,) for k in range(c+1)]], check=chk, init=tuple((x,) for x in init))
def rules(c):
    A = [S for S in antichains(c) if all(max(p) <= c for p in S)]
    A3 = [S for S in A if len(S) <= 2]
    inits = [(0,0,z) for z in range(c+1)] + [(0,z,0) for z in range(1,c+1)] + [(0,1,1),(1,0,1)]
    return [(c,U1,U2,U3,i) for U1 in A for U2 in A for U3 in A3 for i in inits if U1 or U2 or U3]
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
    c = int(sys.argv[1])
    out = f'../data/sweep6_c{c}.jsonl'
    rs = rules(c); print('rules', len(rs), flush=True)
    done = int(open(out + '.progress').read()) if os.path.exists(out + '.progress') else 0
    CH = 4000
    with Pool(3) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=10)
            with open(out, 'a') as f:
                for r in res:
                    if r: f.write(json.dumps(r) + '\n')
            open(out + '.progress', 'w').write(str(st + CH))
            print('done', st + CH, flush=True)
