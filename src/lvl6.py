"""Level-6 A2(2) search, growth-guided. Stage 1: c_eff of (base, ties, pattern) with no initial conditions.
Stage 2 (separate): for rules with c_eff ~ 5/9, sweep initial conditions and test for products."""
import itertools, json, sys
from multiprocessing import Pool
import numpy as np
import ntype
from growth import ceff
src = open('ntype.py').read().replace('dtype=np.int64', 'dtype=np.float64').replace('for v in nxt.values(): v %= PR', 'pass').replace('return tot % PR', 'return tot')
ns = {}; exec(compile(src, 'ntype_f', 'exec'), ns)
gf_f = ns['gf_n']
BANS = [('g', None), ('g', 0), ('g', 1), ('gl', None), ('gl', 0), ('gl', 1)]
BASES = [dict(T2=2, T3=0, tvals=(2, 3, 4)), dict(T2=1, T3=4, tvals=(1, 2, 3)), dict(T2=2, T3=3, tvals=(2, 3, 4))]
PATS = [None] + [(x, y) for x in (2, 3, 4) for y in (1, 2, 3) if x != y]
def rules():
    for bi, B in enumerate(BASES):
        for tb in itertools.product([None] + BANS, repeat=3):
            ties = {t: [b] for t, b in zip(B['tvals'], tb) if b}
            for pat in PATS:
                yield (bi, tuple(tb), pat)
def mk(spec, small=None):
    bi, tb, pat = spec; B = BASES[bi]
    ties = {t: [b] for t, b in zip(B['tvals'], tb) if b}
    return dict(c=2, G1=set(), T2=B['T2'], T3=B['T3'], ties=ties, pat=pat, small=small or {})
def job(spec):
    N = 220
    a = gf_f(mk(spec), N)
    return (spec, ceff(a, 110, N))
if __name__ == '__main__':
    rs = list(rules()); print('rules', len(rs), flush=True)
    out = []
    with Pool(4) as p:
        for r in p.imap_unordered(job, rs, chunksize=8): out.append(r)
    out.sort(key=lambda r: abs(r[1] - 5/9))
    json.dump([(s, v) for s, v in out], open('../data/lvl6_stage1.json', 'w'))
    for s, v in out[:40]: print(round(v, 4), s)
    print('finished', flush=True)
