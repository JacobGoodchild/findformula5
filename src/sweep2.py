"""Sweep 2: window-3 base condition f_i+f_{i+1}+f_{i+2}<=K3 plus per-residue (mod P) local options:
cap on f_i, and 'adjacency' forbids: A1 = parts i,i+1 not both present; A2 = parts i,i+2 not both present.
Resumable. Hits -> data/sweep2_K{K3}_P{P}.jsonl"""
import json, sys, os, itertools, hashlib
from multiprocessing import Pool
from engine2 import gf
from engine import exponents, find_period, describe_product
N = 150
PAIROPTS = {'-': [], 'A1': [((1,1,0),1,'ind')], 'A2': [((1,0,1),1,'ind')], 'A12': [((1,1,0),1,'ind'),((1,0,1),1,'ind')]}
INITS = [(0,0),(0,1),(1,0),(0,2),(1,1)]

def make(K3, P, caps, pops, init):
    cons = [[((1,1,1),K3)] + PAIROPTS[p] for p in pops]
    allow = [tuple(range(c+1)) for c in caps]
    return dict(P=P, W=3, cons=cons, allow=allow, init=init)

def rules(K3, P):
    capset = range(1, K3+1)
    for caps in itertools.product(capset, repeat=P):
        for pops in itertools.product(list(PAIROPTS), repeat=P):
            for init in INITS:
                if sum(init) > K3: continue
                yield (K3, P, caps, pops, init)

def work(spec):
    R = make(*spec)
    s = gf(R, N)
    g = 0
    from math import gcd
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g != 1: return None
    b = exponents(s)
    T = find_period(b, maxper=N//3)
    if T is None: return None
    return dict(spec=spec, T=T, prod=describe_product(b, T), h=hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12])

if __name__ == '__main__':
    K3, P = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/sweep2_K{K3}_P{P}.jsonl'
    rs = list(rules(K3, P)); print('rules', len(rs), flush=True)
    done = int(open(out + '.progress').read()) if os.path.exists(out + '.progress') else 0
    CH = 4000
    with Pool(4) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=25)
            with open(out, 'a') as f:
                for r in res:
                    if r: f.write(json.dumps(r) + '\n')
            open(out + '.progress', 'w').write(str(st + CH))
            print('done', st + CH, flush=True)
