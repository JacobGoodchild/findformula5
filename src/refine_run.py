import itertools, json, sys
from multiprocessing import Pool
from refine import biv_exponents, biv_period, PR
import numpy as np
N, D = 90, 12
def kr2(K3, P, caps, pops, init):
    def chk(r, w):
        f = [v[0] for v in w]
        if sum(f) > K3: return False
        p = pops[r]
        if p in ('A1','A12') and f[0] and f[1]: return False
        if p in ('A2','A12') and f[0] and f[2]: return False
        return True
    return dict(P=P, W=3, allow=[[(k,) for k in range(c+1)] for c in caps], check=chk, init=tuple((x,) for x in init))
from sweep5 import make as make5
TARGETS = {
 'KR9 {1,3,6,8}': kr2(2,3,(2,1,1),('A1','-','A1'),(0,0)),
 'KR9 {2,3,6,7}': kr2(2,3,(2,1,1),('A1','-','A1'),(0,1)),
 'KR9 {3,4,5,6}': kr2(2,3,(2,1,1),('A1','-','A1'),(0,2)),
 'KR9 {2,3,5,8}': kr2(2,3,(1,2,1),('A1','A1','-'),(0,1)),
 'KR9 {1,4,6,7}': kr2(2,3,(1,1,2),('-','A1','A1'),(0,1)),
 'KR12 I5 {1,3,4,6,7,10,11}': make5(3,3,2,((1,2),),(),(0,1)),
 'KR12 I6 {2,3,5,6,7,8,11}': make5(3,3,2,((2,1),),(),(0,2)),
 'KR12 {1,4,5,6,7,9,10}': make5(3,3,2,((1,2),),(),(0,2)),
 'KR12 {1,2,5,6,8,9,11}': make5(3,3,2,((2,1),),(),(0,1)),
 'KR staircase 7': make5(3,4,3,((1,2),(2,1)),((1,3),(3,1)),(0,1)),
 'KR staircase 7a': make5(3,4,3,((1,2),(2,1)),((1,3),(3,1)),(0,3)),
}
def stats():
    out = []
    for m in range(2, 7):
        for k in range(1, m):
            for S in itertools.combinations(range(m), k):
                out.append(('mult', m, S))
    for m in (9, 12):
        for k in (1, 2):
            for S in itertools.combinations(range(m), k): out.append(('mult', m, S))
    out.append(('mult', 1, (0,)))           # total number of parts
    for m in (1, 2, 3):
        for k in range(1, m+1):
            for S in itertools.combinations(range(m), k):
                out.append(('distinct', m, S)); out.append(('repeated', m, S))
    return out
def gf2stat(rule, kind, m, S):
    # generalised: x-degree per (i,f)
    P, W, allow, check = rule['P'], rule['W'], rule['allow'], rule['check']
    init = tuple(rule['init'])
    cur = {init: np.zeros((N+1, D+1), dtype=np.int64)}; cur[init][0, 0] = 1
    for i in range(1, N+1):
        rs = (i - W + 1) % P; rp = i % P; ins = (i % m) in S
        nxt = {}
        for st, poly in cur.items():
            for v in allow[rp]:
                if not check(rs, st + (v,)): continue
                f = v[0]; sh = i*f
                if sh > N: continue
                if kind == 'mult': dx = f if ins else 0
                elif kind == 'distinct': dx = 1 if (ins and f > 0) else 0
                else: dx = 1 if (ins and f >= 2) else 0
                if dx > D: continue
                ns = st[1:] + (v,)
                arr = nxt.get(ns)
                if arr is None: arr = np.zeros((N+1, D+1), dtype=np.int64); nxt[ns] = arr
                if sh == 0: arr += poly
                else: arr[sh:, dx:] += poly[:N+1-sh, :D+1-dx]
        for a in nxt.values(): a %= PR
        cur = nxt
    tot = np.zeros((N+1, D+1), dtype=np.int64)
    for st, poly in cur.items():
        ext = st + (((0,),)*(W-1))
        if all(check((N-W+1+k) % P, ext[k-1:k-1+W]) for k in range(1, W)): tot += poly
    return tot % PR
def job(args):
    name, st = args
    kind, m, S = st
    F = gf2stat(TARGETS[name], kind, m, S)
    e = biv_exponents(F)
    T = biv_period(e, N, D, TMAX=36, Dcheck=6)
    if T is None: return None
    return (name, st, T, {f'{n%T},{j}': v for (n, j), v in e.items() if v and n <= T and j <= 6})
if __name__ == '__main__':
    jobs = [(n, s) for n in TARGETS for s in stats()]
    print('jobs', len(jobs), flush=True)
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=4):
            if r: print('PRODUCT REFINEMENT:', json.dumps(r), flush=True)
    print('finished', flush=True)
