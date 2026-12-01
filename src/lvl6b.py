import itertools, json, sys
from multiprocessing import Pool
import ntype
from lvl6 import mk
from engine import exponents
from census8 import period_mod_p
TOL = float(sys.argv[1]) if len(sys.argv) > 1 else 0.003
N = 180
L6 = {frozenset([2,3,4,5,6,12,13,14,15,16]): '(6,0)', frozenset([1,3,4,6,8,10,12,14,15,17]): '(4,1)', frozenset([2,3,6,7,8,10,11,12,15,16]): '(0,3)'}
SMALLS = [dict(zip((1,2,3), cs)) for cs in itertools.product((0,1,2), repeat=3)]
def job(a):
    spec, small = a
    R = mk(tuple(spec) if not isinstance(spec, tuple) else spec, small)
    R['ties'] = {int(k): [tuple(b) for b in v] for k, v in R['ties'].items()}
    s = ntype.gf_n(R, N)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    b = exponents([int(x) for x in s]); T = period_mod_p(b)
    if not T: return None
    prod = {n % T: b[n] for n in range(1, T+1) if b[n]}
    tag = ''
    if T in (6, 9, 18) and all(v == 1 for v in prod.values()):
        al = frozenset(x for x in range(18) if prod.get(x % T, 0) == 1)
        tag = L6.get(al, '')
    return (spec, small, T, sorted(prod.items()), tag)
if __name__ == '__main__':
    st1 = json.load(open('../data/lvl6_stage1.json'))
    cands = [s for s, v in st1 if abs(v - 5/9) < TOL]
    print('stage-1 candidates within', TOL, ':', len(cands), flush=True)
    jobs = [(tuple([c[0], tuple(tuple(x) if x else None for x in c[1]), tuple(c[2]) if c[2] else None]), sm) for c in cands for sm in SMALLS]
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=4):
            if r: print('PRODUCT', r, flush=True)
    print('finished', flush=True)
