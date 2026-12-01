"""Bivariate refinements of n-colour identities: x marks a statistic of each coloured part m_i."""
import numpy as np, json
from multiprocessing import Pool
from refine import biv_exponents, biv_period, PR
N, D = 80, 12
def gf_ncol_x(allowed, c, s, xdeg):
    K = 2*N + 2
    G = np.zeros((K+1, N+1, D+1), dtype=np.int64)
    H = np.zeros_like(G)
    tot = np.zeros((N+1, D+1), dtype=np.int64); tot[0, 0] = 1
    for m in range(1, N+1):
        new = []
        for i in range(1, m+1):
            if not allowed(m, i): continue
            dx = xdeg(m, i)
            if dx > D: continue
            row = np.zeros((N+1, D+1), dtype=np.int64)
            if m - i >= s: row[m, dx] += 1
            lim = m - i - c
            if lim >= 2:
                row[m:, dx:] += H[min(lim, K)][:N+1-m, :D+1-dx]
            row %= PR
            new.append((m + i, row))
        for k, row in new:
            G[k] += row; tot += row
        G %= PR; tot %= PR
        H = np.cumsum(G, axis=0) % PR
    return tot
STATS = {
 'i==m': lambda m,i: 1 if i == m else 0, 'i==1': lambda m,i: 1 if i == 1 else 0,
 'i odd': lambda m,i: i % 2, 'i even': lambda m,i: 1 - i % 2, 'm odd': lambda m,i: m % 2, 'm even': lambda m,i: 1 - m % 2,
 'i==m(2)': lambda m,i: 1 if (i-m) % 2 == 0 else 0, 'i!=m(2)': lambda m,i: (i-m) % 2,
 'i==1 or i==m': lambda m,i: 1 if i in (1, m) else 0, 'i>=2': lambda m,i: 1 if i >= 2 else 0,
 'all parts': lambda m,i: 1, 'm==0(3)': lambda m,i: 1 if m % 3 == 0 else 0, 'i==0(3)': lambda m,i: 1 if i % 3 == 0 else 0,
 'm+i==0(3)': lambda m,i: 1 if (m+i) % 3 == 0 else 0, 'm-i==0(3)': lambda m,i: 1 if (m-i) % 3 == 0 else 0,
 'm-i==0(2)&m odd': lambda m,i: 1 if (m-i) % 2 == 0 and m % 2 else 0,
}
TARGETS = {'AA Thm18 (wd>=1) mod 10': (lambda m,i: True, 1, 0), 'AA Thm19 (wd>=0) mod 14': (lambda m,i: True, 0, 0),
           'Andrews SIP even subscripts mod 16 (wd>=1)': (lambda m,i: i % 2 == 0, 1, 0),
           'Agarwal mod 20 (i!=m(2), wd>=0)': (lambda m,i: (i-m) % 2 == 1, 0, 0),
           'Agarwal mod 20 odd+(±4) (i==m(2), wd>=0)': (lambda m,i: (i-m) % 2 == 0, 0, 0)}
def job(a):
    t, st = a
    al, c, s = TARGETS[t]
    F = gf_ncol_x(al, c, s, STATS[st])
    e = biv_exponents(F); T = biv_period(e, N, D, TMAX=30, Dcheck=5)
    if T is None: return None
    if all(v == 0 for (n, j), v in e.items() if j > 0): return None
    return (t, st, T, {f'{n%T},{j}': v for (n, j), v in e.items() if v and n <= T and j <= 5})
if __name__ == '__main__':
    jobs = [(t, s) for t in TARGETS for s in STATS]
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs):
            if r: print('PRODUCT REFINEMENT:', json.dumps(r), flush=True)
    print('finished', len(jobs), 'tests', flush=True)
