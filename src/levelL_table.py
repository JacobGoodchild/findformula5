"""For L=1..5: all starting conditions (caps on parts 1..L+1, others default L) giving products; then exact check."""
import itertools, sys, json
from multiprocessing import Pool
from levelL import count
from engine import exponents
from census8 import period_mod_p
from partutil import prod
N = 220
def a2_targets(L):
    lev = 2*L + 1; M = 2*lev + 6; out = {}
    for k1 in range(0, lev//2 + 1):
        k0 = lev - 2*k1
        a, b = k0 + 1, k1 + 1
        excl = {0, M//2, a % M, (-a) % M, b % M, (-b) % M, (a+b) % M, (-(a+b)) % M}
        out[(k0, k1)] = (M, frozenset(r for r in range(M) if r not in excl), a == b)
    return out
def job(a):
    L, cs = a
    caps = {i+1: c for i, c in enumerate(cs)}
    s = count(L, N, caps)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    b = exponents([int(x) for x in s]); T = period_mod_p(b)
    if T: return (L, cs, T, {n % T: b[n] for n in range(1, T+1) if b[n]})
if __name__ == '__main__':
    res = []
    jobs = [(L, cs) for L in range(1, 6) for cs in itertools.product(range(L+1), repeat=min(L+1, 4))]
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs, chunksize=2):
            if r: res.append(r)
    table = []
    for L in range(1, 6):
        tg = a2_targets(L)
        print(f'--- L={L}: A2(2) level {2*L+1}, modulus {2*(2*L+1)+6}')
        for (k0, k1), (M, allowed, degen) in sorted(tg.items()):
            hits = [r for r in res if r[0] == L and all(v == 1 for v in r[3].values()) and
                    {x % M for x in range(1, 3*M) if r[3].get(x % r[2], 0) == 1} == {x % M for x in range(1, 3*M) if x % M in allowed}]
            starts = sorted(set(h[1] for h in hits))
            print(f'   weight ({k0},{k1}){" [a=b degenerate]" if degen else ""}: parts in {sorted(allowed)} mod {M}:',
                  f'starting caps on parts 1..: {starts[:4]}' if starts else 'NOT FOUND (pure parts-product form)')
            table.append(dict(L=L, weight=(k0, k1), M=M, allowed=sorted(allowed), degenerate=degen, starts=starts))
        others = [r for r in res if r[0] == L and not all(v == 1 for v in r[3].values())]
        for r in others[:3]: print('   other (signed) product:', r[1], r[2], sorted(r[3].items()))
    json.dump(table, open('../data/levelL_table.json', 'w'), default=list)
