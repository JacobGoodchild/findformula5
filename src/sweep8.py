"""Sweep 8: distinct parts; for each residue r mod P, a set D_r of forbidden differences d in {1..W-1}:
parts i and i+d may not both appear when i % P == r. Fictitious init parts at 0,-1,..(given as bits)."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
N = 150
def make(P, W, D, init):
    Ds = [tuple(d) for d in D]
    def chk(r, w):
        if w[0][0]:
            for d in Ds[r]:
                if w[d][0]: return False
        return True
    return dict(P=P, W=W, allow=[[(0,),(1,)]]*P, check=chk, init=tuple((x,) for x in init))
def rules(P, W):
    opts = [c for k in range(W) for c in itertools.combinations(range(1, W), k)]
    inits = list(itertools.product((0,1), repeat=W-1))
    for D in itertools.product(opts, repeat=P):
        if all(len(d) == 0 for d in D): continue
        for init in inits:
            yield (P, W, D, init)
def work(spec):
    s = gf(make(*spec), N)
    if s[0] != 1: return None
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g != 1: return None
    b = exponents(s)
    T = find_period(b, maxper=N//3)
    if T is None: return None
    return dict(spec=spec, T=T, prod=describe_product(b, T), h=hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12])
if __name__ == '__main__':
    P, W = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/sweep8_P{P}_W{W}.jsonl'
    rs = list(rules(P, W)); print('rules', len(rs), flush=True)
    done = int(open(out + '.progress').read()) if os.path.exists(out + '.progress') else 0
    CH = 8000
    with Pool(int(os.environ.get('NPROC', 4))) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=50)
            with open(out, 'a') as f:
                for r in res:
                    if r: f.write(json.dumps(r) + '\n')
            open(out + '.progress', 'w').write(str(st + CH))
            print('done', st + CH, flush=True)
