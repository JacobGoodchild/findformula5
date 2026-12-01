"""Signed counts: sum over partitions of zeta^{stat} q^|pi| for zeta = -1 (and cube roots of unity via mod-p),
stat = weighted count of parts by residue mod m (weights 0/1). Test product form (periodic exponents)."""
import itertools
from multiprocessing import Pool
import numpy as np
import refine_run as R
from refine_run2 import gfw
from engine import exponents
from census8 import period_mod_p
PR = 2147483647
R.D = 40; R.N = 120
# primitive cube root of unity mod PR exists iff 3 | PR-1 ; PR-1 = 2*3^2*7*11*31*151*331
g = 7
w3 = pow(g, (PR-1)//3, PR); assert pow(w3, 3, PR) == 1 and w3 != 1
def job(a):
    name, m, wts = a
    F = gfw(R.TARGETS[name], wts, m)   # array [q][x]
    out = []
    for zname, z in (('-1', PR-1), ('w3', w3)):
        zp = [pow(z, k, PR) for k in range(R.D+1)]
        s = [int(sum(int(F[b][k])*zp[k] for k in range(R.D+1)) % PR) for b in range(R.N+1)]
        if s[0] != 1: continue
        b = exponents(s); T = period_mod_p(b)
        if T: out.append((name, m, wts, zname, T, {n % T: b[n] for n in range(1, T+1) if b[n]}))
    return out
if __name__ == '__main__':
    jobs = []
    for name in R.TARGETS:
        for m in (1, 2, 3, 6):
            for wts in itertools.product((0,1), repeat=m):
                if max(wts) > 0: jobs.append((name, m, wts))
    print('jobs', len(jobs), flush=True)
    with Pool(2) as p:
        for r in p.imap_unordered(job, jobs, chunksize=4):
            for x in r: print('SIGNED PRODUCT:', x, flush=True)
    print('finished', flush=True)
