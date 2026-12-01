import itertools, json
from multiprocessing import Pool
from nandi import gf_nandi
from refine import biv_exponents, biv_period
N, D = 84, 10
def stats():
    out = []
    for m in range(2, 8):
        for k in range(1, m):
            for S in itertools.combinations(range(m), k): out.append(('set', m, S))
    for k in (1, 2):
        for S in itertools.combinations(range(14), k): out.append(('set', 14, S))
    for m in (2, 3, 4):
        for w in itertools.product((0, 1, 2), repeat=m):
            if max(w) > 0 and len(set(w)) > 1: out.append(('wt', m, w))
    return out
def job(a):
    which, st = a
    kind, m, S = st
    xs = (lambda x: 1 if x % m in S else 0) if kind == 'set' else (lambda x: S[x % m])
    F = gf_nandi(which, N, D, xs)
    e = biv_exponents(F); T = biv_period(e, N, D, TMAX=28, Dcheck=5)
    if T is None: return None
    if all(v == 0 for (n, j), v in e.items() if j > 0): return None
    return ('N%d' % which, st, T, {f'{n%T},{j}': v for (n, j), v in e.items() if v and n <= T and j <= 5})
if __name__ == '__main__':
    jobs = [(w, s) for w in (1, 2, 3) for s in stats()]
    print('jobs', len(jobs), flush=True)
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=4):
            if r: print('PRODUCT REFINEMENT:', json.dumps(r), flush=True)
    print('finished', flush=True)
