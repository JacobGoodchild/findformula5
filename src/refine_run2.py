import itertools, json
from multiprocessing import Pool
import refine_run as R
from refine import biv_exponents, biv_period, PR
import numpy as np
def gfw(rule, wts, m):
    N, D = R.N, R.D
    P, W, allow, check = rule['P'], rule['W'], rule['allow'], rule['check']
    init = tuple(rule['init'])
    cur = {init: np.zeros((N+1, D+1), dtype=np.int64)}; cur[init][0, 0] = 1
    for i in range(1, N+1):
        rs = (i - W + 1) % P; rp = i % P; w = wts[i % m]
        nxt = {}
        for st, poly in cur.items():
            for v in allow[rp]:
                if not check(rs, st + (v,)): continue
                f = v[0]; sh = i*f; dx = w*f
                if sh > N or dx > D: continue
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
def job(a):
    name, m, wts = a
    F = gfw(R.TARGETS[name], wts, m)
    e = biv_exponents(F); T = biv_period(e, R.N, R.D, TMAX=36, Dcheck=6)
    if T is None: return None
    if all(v == 0 for (n, j), v in e.items() if j > 0): return None   # x absent: trivial
    return (name, m, wts, T)
if __name__ == '__main__':
    jobs = []
    for name in R.TARGETS:
        for m in (3, 6):
            for wts in itertools.product((0,1,2), repeat=m):
                if len(set(wts)) > 1 and max(wts) > 0: jobs.append((name, m, wts))
    print('jobs', len(jobs), flush=True)
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=8):
            if r: print('PRODUCT REFINEMENT:', r, flush=True)
    print('finished', flush=True)
