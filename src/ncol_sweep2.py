import json, itertools, hashlib
from multiprocessing import Pool
from ncolour2 import gf_ncol2
from ncol_sweep import SUB
from engine import exponents
from census8 import period_mod_p
N = 140
def rules():
    for so, se in itertools.product(SUB, SUB):
        if so == se == 'none': continue
        for cs in itertools.product(range(3), repeat=4):
            if len(set(cs)) == 1: continue          # uniform thresholds already swept
            for s in range(3):
                yield (so, se, cs, s)
def work(spec):
    so, se, cs, s = spec
    if so == 'none' or se == 'none':
        # thresholds involving a forbidden parity are irrelevant: canonicalise to avoid duplicates
        pass
    cth = {(0,0): cs[0], (0,1): cs[1], (1,0): cs[2], (1,1): cs[3]}
    al = lambda m, i: SUB[so](m, i) if m % 2 else SUB[se](m, i)
    ser = gf_ncol2(al, cth, s, N)
    if all(int(x) == 0 for x in ser[1:]): return None
    from math import gcd
    g = 0
    for k, x in enumerate(ser):
        if x and k: g = gcd(g, k)
    b = exponents(ser); T = period_mod_p(b)
    if T is None: return None
    return dict(spec=spec, T=T, prod={n % T: b[n] for n in range(1, T+1) if b[n]}, gcd=g,
                h=hashlib.md5(str([int(x) for x in ser]).encode()).hexdigest()[:12])
if __name__ == '__main__':
    rs = [r for r in rules() if not ((r[0] == 'none' or r[1] == 'none'))]
    print('rules', len(rs), flush=True)
    with Pool(4) as p, open('../data/ncol_sweep2.jsonl', 'w') as f:
        for k, r in enumerate(p.imap_unordered(work, rs, chunksize=8)):
            if r: f.write(json.dumps(r) + '\n'); f.flush()
            if k % 2000 == 0: print('progress', k, flush=True)
    print('finished', flush=True)
