import json, itertools, hashlib, sys
from multiprocessing import Pool
from ncolour import gf_ncol
from engine import exponents
from census8 import period_mod_p
N = 150
SUB = {'all': lambda m,i: True, 'i=m(2)': lambda m,i: (i-m) % 2 == 0, 'i!=m(2)': lambda m,i: (i-m) % 2 == 1,
       'i odd': lambda m,i: i % 2 == 1, 'i even': lambda m,i: i % 2 == 0, 'i in{1,m}': lambda m,i: i in (1, m),
       'i=1': lambda m,i: i == 1, 'i=m': lambda m,i: i == m, 'i<=2': lambda m,i: i <= 2, 'i>=m-1': lambda m,i: i >= m-1,
       'none': lambda m,i: False}
def rules():
    for so, se in itertools.product(SUB, SUB):
        if so == se == 'none': continue
        for c in range(4):
            for s in range(4):
                yield (so, se, c, s)
def work(spec):
    so, se, c, s = spec
    al = lambda m, i: SUB[so](m, i) if m % 2 else SUB[se](m, i)
    ser = gf_ncol(al, c, s, N)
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
    rs = list(rules()); print('rules', len(rs), flush=True)
    with Pool(4) as p, open('../data/ncol_sweep.jsonl', 'w') as f:
        for r in p.imap_unordered(work, rs, chunksize=4):
            if r: f.write(json.dumps(r) + '\n'); f.flush()
    print('finished', flush=True)
