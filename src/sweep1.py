"""Sweep 1: periodic frequency-window rules.  Resumable; writes hits to data/sweep1_hits.jsonl"""
import json, sys, os, itertools, hashlib
from multiprocessing import Pool
from engine import gf_rule, exponents, find_period, describe_product

N = 160
CW = {2: [(1,1),(1,2),(2,1),(2,2)],
      3: [(1,1,1),(1,0,1),(1,1,0),(0,1,1),(1,2,1),(2,1,1),(1,1,2),(1,0,2),(2,0,1)]}
ALLOWS = [(0,1),(0,1,2),(0,1,2,3),(0,2),(0,2,4),(0,1,3),(0,),(0,3),(0,1,2,3,4)]
KS = [0,1,2,3,4,None]

def rules(P, W):
    wins = [(c,K) for c in CW[W] for K in KS if K is not None] + [((1,)*W, None)]
    inits = list(itertools.product(range(3), repeat=W-1))
    for win in itertools.product(wins, repeat=P):
        if all(K is None for c,K in win): continue
        for allow in itertools.product(ALLOWS, repeat=P):
            if all(a==(0,) for a in allow): continue
            for init in inits:
                yield dict(P=P, W=W, win=[list(w) for w in win], allow=[list(a) for a in allow], init=list(init))

def norm(R):
    return dict(P=R['P'], W=R['W'], win=[(tuple(c),K) for c,K in R['win']],
                allow=[tuple(a) for a in R['allow']], init=tuple(R['init']))

def work(R):
    try:
        s = gf_rule(norm(R), N)
    except Exception as e:
        return None
    if all(x == 0 for x in s[1:]): return None
    b = exponents(s)
    T = find_period(b, maxper=N//3)
    if T is None: return None
    return dict(rule=R, T=T, prod=describe_product(b,T), h=hashlib.md5(str(list(s[:N+1])).encode()).hexdigest()[:12])

if __name__ == '__main__':
    P, W = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/sweep1_P{P}W{W}.jsonl'
    rs = list(rules(P, W))
    print('rules', len(rs), flush=True)
    done = 0
    if os.path.exists(out + '.progress'):
        done = int(open(out + '.progress').read())
    CH = 2000
    with Pool(4) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=20)
            with open(out, 'a') as f:
                for r in res:
                    if r: f.write(json.dumps(r) + '\n')
            open(out + '.progress','w').write(str(st+CH))
            print('done', st+CH, flush=True)
