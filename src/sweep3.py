"""Sweep 3: base f_i+f_{i+1}+f_{i+2}<=K3, per residue mod P: cap, upward-closed ban on (f_i,f_{i+1}),
optional ban of parts i and i+2 together."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine2 import gf
from engine import exponents, find_period, describe_product
N = 120
BANS = {'-': [], 'b22': [(2,2)], 'b12': [(1,2)], 'b21': [(2,1)], 'b12+21': [(1,2),(2,1)], 'b11': [(1,1)],
        'b13':[(1,3)], 'b31':[(3,1)]}
def make(K3, P, caps, bans, a2s, init):
    cons = []
    for r in range(P):
        L = [((1,1,1), K3)] + [((a,b,0), 0, 'ge') for a,b in BANS[bans[r]]]
        if a2s[r]: L.append(((1,0,1),1,'ind'))
        cons.append(L)
    return dict(P=P, W=3, cons=cons, allow=[tuple(range(c+1)) for c in caps], init=init)

def rules(K3, P):
    caps_set = [1,2] if K3 == 2 else [1,2,3]
    banlist = ['-','b22','b12','b21','b12+21','b11'] + (['b13','b31'] if K3==3 else [])
    inits = [i for i in itertools.product(range(K3+1), repeat=2) if sum(i) <= K3]
    seen = set()
    for caps in itertools.product(caps_set, repeat=P):
        if max(caps) == 1 and K3 == 3: continue
        for bans in itertools.product(banlist, repeat=P):
            # skip bans that are vacuous given caps (canonical: replace by '-')
            ok = True
            for r in range(P):
                c0, c1 = caps[r], caps[(r+1) % P]
                if any(a > c0 or b > c1 for a,b in BANS[bans[r]]): ok = False
                if bans[r] in ('b12+21',) and (c0 < 2 or c1 < 2): ok = False
            if not ok: continue
            for a2s in itertools.product([0,1], repeat=P):
                for init in inits:
                    yield (K3, P, caps, bans, a2s, init)

def work(spec):
    try:
        s = gf(make(*spec), N)
    except Exception as e:
        return None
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
    out = f'../data/sweep3_K{K3}_P{P}.jsonl'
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
