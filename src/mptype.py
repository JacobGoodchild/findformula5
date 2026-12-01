"""MP-type rules: period P; for window starting at i (i%P==r): for each offset-pattern p in S_r: sum_{o in p} f_{i+o} <= K.
Global cap f<=K. Init fictitious (f_{-2},f_{-1},f_0). Flags A2(2) even-level targets (mod 14 Nandi, mod 18 level 6)."""
import itertools, json, sys
from multiprocessing import Pool
from engine3 import gf
from engine import exponents
from census8 import period_mod_p
N = 170
PATS = [(0,1), (0,2), (0,3), (0,1,2), (0,1,3), (0,2,3)]
def tgt():
    T = {}
    for lev in (4, 6):
        M = 2*lev + 6
        for k1 in range(lev//2 + 1):
            k0 = lev - 2*k1; a, b = k0+1, k1+1
            ex = {0, M//2, a, M-a, b, M-b, (a+b) % M, (M-a-b) % M}
            T[(M, frozenset(r for r in range(M) if r not in ex))] = f'A2(2) level {lev} weight ({k0},{k1})'
    return T
TG = tgt()
def make(P, K, S, init):
    def chk(r, w):
        f = [v[0] for v in w]
        for p in S[r]:
            if sum(f[o] for o in p) > K: return False
        return True
    return dict(P=P, W=4, allow=[[(x,) for x in range(K+1)]]*P, check=chk, init=tuple((x,) for x in init))
def rules(P, K):
    opts = [()] + [(p,) for p in PATS] + list(itertools.combinations(PATS, 2))
    inits = [(0,0,0),(0,0,1),(0,1,0),(0,0,2),(1,0,0),(0,1,1),(0,2,0),(0,0,3)]
    for S in itertools.product(opts, repeat=P):
        if all(len(s) == 0 for s in S): continue
        for init in inits:
            if max(init) > K: continue
            yield (P, K, S, init)
def job(spec):
    s = gf(make(*spec), N)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    from math import gcd
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g > 1: return None
    b = exponents(s); T = period_mod_p(b)
    if not T: return None
    prod = {n % T: b[n] for n in range(1, T+1) if b[n]}
    return dict(spec=spec, T=T, prod=prod)
if __name__ == '__main__':
    jobs = []
    for P, K in [(1,2),(1,3),(2,2),(2,3),(3,2),(3,3)]:
        jobs += list(rules(P, K))
    print('rules', len(jobs), flush=True)
    seen = {}
    with Pool(4) as p, open('../data/mptype.jsonl', 'w') as f:
        for k, r in enumerate(p.imap_unordered(job, jobs, chunksize=32)):
            if r:
                f.write(json.dumps(r) + '\n')
                key = (r['T'], tuple(sorted(r['prod'].items())))
                if key not in seen:
                    seen[key] = r['spec']
                    flag = ''
                    if all(v == 1 for v in r['prod'].values()):
                        for (M, al), name in TG.items():
                            if M % r['T'] == 0 and {x for x in range(M) if r['prod'].get(x % r['T'], 0) == 1} == set(al):
                                flag = '  <<< ' + name
                    print('PRODUCT', r['T'], sorted(r['prod'].items()), r['spec'], flag, flush=True)
            if k % 50000 == 0: print('progress', k, flush=True)
    print('finished', flush=True)
