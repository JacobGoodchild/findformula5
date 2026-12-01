"""Detect rules whose GF S satisfies: S * M is SPARSE (theta-like) for a simple multiplier M, while S itself is not a
single product.  Such S are linear combinations of theta-quotients, e.g. sums of two infinite products."""
import numpy as np, json, sys, itertools, hashlib, math
from multiprocessing import Pool
from engine3 import gf, PR
from engine import exponents
from census8 import period_mod_p
N = 250
def series_prod(f, N):
    """prod_{n>=1} (1-q^n)^{f(n)} mod PR"""
    a = np.zeros(N+1, dtype=object); a[0] = 1
    a = [1] + [0]*N
    for n in range(1, N+1):
        e = f(n)
        for _ in range(abs(e)):
            if e > 0:
                for k in range(N, n-1, -1): a[k] = (a[k] - a[k-n]) % PR
            else:
                for k in range(n, N+1): a[k] = (a[k] + a[k-n]) % PR
    return np.array(a, dtype=np.int64)
MULTS = {'(q)': series_prod(lambda n: 1, N)}
for k in (1, 2, 3, 4):
    MULTS[f'(q)/(q^{k};q^{2*k})'] = series_prod(lambda n, k=k: 1 - (1 if n % (2*k) == k else 0), N)
def mulmod(a, b):
    out = np.zeros(N+1, dtype=object)
    bo = [int(x) for x in b]
    for i, x in enumerate(a):
        x = int(x)
        if x:
            for j in range(N+1-i):
                if bo[j]: out[i+j] += x*bo[j]
    return np.array([int(v) % PR for v in out], dtype=np.int64)
def signed(v): v = int(v); return v if v < PR//2 else v - PR
LIM = int(6*math.sqrt(N))
def analyse(s):
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    b = exponents(s)
    if period_mod_p(b): return None                  # single product: not our target
    res = []
    for name, M in MULTS.items():
        t = mulmod(s, M)
        nz = [(i, signed(t[i])) for i in range(N+1) if t[i]]
        if len(nz) <= LIM and max(abs(v) for _, v in nz) <= 4:
            res.append((name, len(nz), nz[:14]))
    return res or None
# ---- rule spaces ----
def space(name):
    if name.startswith('s8'):
        import sweep8
        P, W = map(int, name[2:].split('_'))
        return [('s8', r) for r in sweep8.rules(P, W)]
    if name.startswith('pat'):
        import sweep3
        K, P = map(int, name[3:].split('_'))
        return [('pat', r) for r in sweep3.rules(K, P)]
    if name.startswith('uni'):
        import sweep5
        W, K = map(int, name[3:].split('_'))
        return [('uni', r) for r in sweep5.rules(W, K) if r[2] <= 3]
def mk(kind, spec):
    if kind == 's8':
        import sweep8; return sweep8.make(*spec)
    if kind == 'pat':
        import sweep3b; return sweep3b.make(*spec)
    if kind == 'uni':
        import sweep5; return sweep5.make(*spec)
def job(a):
    kind, spec = a
    s = gf(mk(kind, spec), N)
    r = analyse(s)
    if r: return dict(kind=kind, spec=spec, hits=r, h=hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12])
if __name__ == '__main__':
    for sp in sys.argv[1:]:
        jobs = space(sp)
        print(sp, 'rules', len(jobs), flush=True)
        with Pool(4) as p, open(f'../data/theta_{sp}.jsonl', 'w') as f:
            for r in p.imap_unordered(job, jobs, chunksize=16):
                if r: f.write(json.dumps(r) + '\n'); f.flush()
        print(sp, 'done', flush=True)
