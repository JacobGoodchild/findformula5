"""Sweep 5 (uniform, P=1): base: sum of f over window of W consecutive sizes <= KW (W in {2,3,4});
cap c on f; upward-closed ban set U1 on (f_m, f_{m+1}) and U2 on (f_m, f_{m+2}) (antichains of minimal
banned pairs in {1..c}^2). Exhaustive for small c."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
N = 150

def antichains(c):
    pts = [(a,b) for a in range(1,c+1) for b in range(1,c+1)]
    res = []
    for k in range(0, c+1):
        for S in itertools.combinations(pts, k):
            if all(not (x[0]<=y[0] and x[1]<=y[1]) for x in S for y in S if x!=y):
                res.append(S)
    return res

def make(W, KW, c, U1, U2, init):
    def chk(r, w):
        f = [v[0] for v in w]
        if sum(f) > KW: return False
        for a,b in U1:
            if f[0] >= a and f[1] >= b: return False
        if W >= 3:
            for a,b in U2:
                if f[0] >= a and f[2] >= b: return False
        return True
    return dict(P=1, W=W, allow=[[(k,) for k in range(c+1)]], check=chk, init=tuple((x,) for x in init))

def rules(W, KW):
    out = []
    for c in range(1, min(KW, 4)+1):
        A = antichains(c)
        A2 = A if W >= 3 else [()]
        inits = [i for i in itertools.product(range(c+1), repeat=W-1) if sum(i) <= KW]
        for U1 in A:
            for U2 in A2:
                for init in inits:
                    out.append((W, KW, c, U1, U2, init))
    return out

def work(spec):
    s = gf(make(*spec), N)
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g != 1: return None
    b = exponents(s)
    T = find_period(b, maxper=N//3)
    if T is None: return None
    return dict(spec=spec, T=T, prod=describe_product(b, T), h=hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12])

if __name__ == '__main__':
    W, KW = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/sweep5_W{W}_K{KW}.jsonl'
    rs = rules(W, KW); print('rules', len(rs), flush=True)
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
