"""Level-6 search v2: up to 2 tie-bans per tie value (Nandi needs 2). Stage 1 growth filter, stage 2 products."""
import itertools, json, sys
from multiprocessing import Pool
import numpy as np
import ntype
from growth import ceff
from engine import exponents
from census8 import period_mod_p
src = open('ntype.py').read().replace('dtype=np.int64', 'dtype=np.float64').replace('for v in nxt.values(): v %= PR', 'pass').replace('return tot % PR', 'return tot')
ns = {}; exec(compile(src, 'ntype_f', 'exec'), ns); gf_f = ns['gf_n']
BANS = [('g', None), ('g', 0), ('g', 1), ('gl', None), ('gl', 0), ('gl', 1)]
TIEOPTS = [()] + [(b,) for b in BANS] + list(itertools.combinations(BANS, 2))
BASES = {'L6a': dict(G1=(), T2=2, T3=0), 'L6b': dict(G1=(), T2=2, T3=3), 'L6c': dict(G1=(), T2=1, T3=4),
         'L4': dict(G1=(1,), T2=3, T3=0)}
PATS = [None, (2, 1), (3, 1), (3, 2), (4, 2)]
def mk(spec, small=None):
    base, t1, t2, pat = spec; B = BASES[base]
    T = B['T2'] if B['T2'] > 1 else 2
    ties = {}
    if t1: ties[T] = list(t1)
    if t2: ties[T+1] = list(t2)
    return dict(c=2, G1=set(B['G1']), T2=B['T2'], T3=B['T3'], ties=ties, pat=pat, small=small or {})
def s1(spec):
    N = 150
    return (spec, ceff(gf_f(mk(spec), N), 75, N))
L6 = {frozenset([2,3,4,5,6,12,13,14,15,16]): 'L6(6,0)', frozenset([1,3,4,6,8,10,12,14,15,17]): 'L6(4,1)', frozenset([2,3,6,7,8,10,11,12,15,16]): 'L6(0,3)',
      frozenset([2,3,4,10,11,12]): 'L4 N1', frozenset([1,4,6,8,10,13]): 'L4 N2', frozenset([2,5,6,8,9,12]): 'L4 N3'}
SMALLS = [dict(zip((1,2,3), cs)) for cs in itertools.product((0,1,2), repeat=3)]
def s2(a):
    spec, small = a
    s = ntype.gf_n(mk(spec, small), 170)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    b = exponents([int(x) for x in s]); T = period_mod_p(b)
    if not T: return None
    prod = {n % T: b[n] for n in range(1, T+1) if b[n]}
    tag = ''
    if all(v == 1 for v in prod.values()):
        for M in (14, 18):
            if M % T == 0:
                tag = L6.get(frozenset(x for x in range(M) if prod.get(x % T, 0) == 1), tag)
    return (spec, small, T, sorted(prod.items()), tag)
if __name__ == '__main__':
    target = {'L6a': 5/9, 'L6b': 5/9, 'L6c': 5/9, 'L4': 3/7}
    specs = [(b, t1, t2, p) for b in BASES for t1 in TIEOPTS for t2 in TIEOPTS for p in PATS]
    print('stage1 rules', len(specs), flush=True)
    with Pool(4) as pool:
        r1 = list(pool.imap_unordered(s1, specs, chunksize=16))
    cands = [s for s, v in r1 if abs(v - target[s[0]]) < 0.0015]
    print('stage1 candidates', len(cands), ' (L4 sanity: Nandi spec present?',
          any(s[0] == 'L4' and set(s[1]) == {('g', None), ('gl', 1)} and set(s[2]) == {('g', 1), ('gl', 1)} and s[3] == (3, 2) for s in cands), ')', flush=True)
    jobs = [(s, sm) for s in cands for sm in SMALLS]
    print('stage2 jobs', len(jobs), flush=True)
    with Pool(4) as pool:
        for r in pool.imap_unordered(s2, jobs, chunksize=4):
            if r: print('PRODUCT', r, flush=True)
    print('finished', flush=True)
