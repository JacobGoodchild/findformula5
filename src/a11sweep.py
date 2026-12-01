import itertools, json
from multiprocessing import Pool
from a11dp import count
from engine import exponents
from census8 import period_mod_p
N = 160
def job(a):
    c1, c2, c3, fict, sh = a
    s = count(N, caps={1: c1, 2: c2, 3: c3}, fict=fict, mod3shift=sh)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    b = exponents([int(x) for x in s]); T = period_mod_p(b)
    if T: return (a, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items()))
if __name__ == '__main__':
    jobs = [(c1, c2, c3, f, sh) for c1, c2, c3 in itertools.product(range(3), repeat=3)
            for f in itertools.product(range(3), repeat=3) for sh in range(3)]
    print('jobs', len(jobs), flush=True)
    seen = {}
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=8):
            if r:
                key = (r[1], tuple(r[2]))
                seen.setdefault(key, []).append(r[0])
    for key, L in sorted(seen.items()):
        print('period', key[0], key[1], ' #starts', len(L), ' e.g.', L[:3])
    print('finished')
