"""Sweep 3b = sweep3 rule space on the fast cached engine3. Same specs as sweep3."""
import json, sys, os, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
from sweep3 import BANS, rules
N = 120
def make(K3, P, caps, bans, a2s, init):
    B = [BANS[b] for b in bans]
    def chk(r, w):
        f0, f1, f2 = w[0][0], w[1][0], w[2][0]
        if f0 + f1 + f2 > K3: return False
        for a, b in B[r]:
            if f0 >= a and f1 >= b: return False
        if a2s[r] and f0 and f2: return False
        return True
    allow = [[(k,) for k in range(c+1)] for c in caps]
    return dict(P=P, W=3, allow=allow, check=chk, init=tuple((x,) for x in init))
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
    K3, P = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/sweep3b_K{K3}_P{P}.jsonl'
    rs = list(rules(K3, P)); print('rules', len(rs), flush=True)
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
