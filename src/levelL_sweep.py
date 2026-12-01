import itertools, sys
from multiprocessing import Pool
from levelL import count
from engine import exponents
from census8 import period_mod_p
N = 200
def job(a):
    L, caps = a
    s = count(L, N, dict(caps))
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    b = exponents([int(x) for x in s]); T = period_mod_p(b)
    if T: return (L, caps, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items()))
if __name__ == '__main__':
    jobs = []
    for L in (1, 2, 3, 4):
        for cs in itertools.product(range(L+1), repeat=min(L+1, 4)):
            jobs.append((L, tuple((i+1, c) for i, c in enumerate(cs))))
    print('jobs', len(jobs), flush=True)
    seen = {}
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=2):
            if r: seen.setdefault((r[0], r[2], tuple(r[3])), []).append(r[1])
    for k, v in sorted(seen.items()):
        print('L=%d period %d %s  starts e.g. %s (#%d)' % (k[0], k[1], list(k[2]), v[0], len(v)))
