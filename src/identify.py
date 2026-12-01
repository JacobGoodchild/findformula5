"""Identify product hits from census files against a library of known product sides."""
import json, sys, glob, collections
from schurtype import classify as dp_classify
def key(T, prod):
    return (T, tuple(sorted((int(k) % T, v) for k, v in prod.items())))
def canon(T, prod):
    """reduce to minimal period"""
    p = {int(k) % T: v for k, v in prod.items()}
    for t in range(1, T+1):
        if T % t == 0 and all(p.get(r, 0) == p.get(r % t, 0) for r in range(T)):
            return t, {r: p[r] for r in range(t) if p.get(r, 0)}
    return T, p
def parts_in(M, res):
    return {r % M: 1 for r in res}
LIB = {}
def add(name, M, prod):
    T, p = canon(M, prod); LIB[(T, tuple(sorted(p.items())))] = name
add('Rogers-Ramanujan 1 (parts ±1 mod 5)', 5, parts_in(5, [1,4]))
add('Rogers-Ramanujan 2 (parts ±2 mod 5)', 5, parts_in(5, [2,3]))
for k in range(2, 6):
    M = 2*k+1
    for i in range(1, k+1):
        add(f'Andrews-Gordon (k={k},i={i}) mod {M}', M, parts_in(M, [r for r in range(1, M) if r not in (i, M-i)]))
add('Gollnitz-Gordon 1 (1,4,7 mod 8)', 8, parts_in(8, [1,4,7]))
add('Gollnitz-Gordon 2 (3,4,5 mod 8)', 8, parts_in(8, [3,4,5]))
add('Little Gollnitz 1 (1,5,6 mod 8)', 8, parts_in(8, [1,5,6]))
add('Little Gollnitz 2 (2,3,7 mod 8)', 8, parts_in(8, [2,3,7]))
add('Capparelli 1 (2,3,9,10 mod 12)', 12, parts_in(12, [2,3,9,10]))
add('Schur (parts ±1 mod 6)', 6, parts_in(6, [1,5]))
add('KR mod 9 I1', 9, parts_in(9, [1,3,6,8])); add('KR mod 9 I2', 9, parts_in(9, [2,3,6,7]))
add('KR mod 9 I3', 9, parts_in(9, [3,4,5,6])); add('KR mod 9 I4', 9, parts_in(9, [2,3,5,8]))
add('Hickerson/KR mod 9 (1,4,6,7)', 9, parts_in(9, [1,4,6,7]))
add('KR mod 12 I5', 12, parts_in(12, [1,3,4,6,7,10,11])); add('KR mod 12 I6', 12, parts_in(12, [2,3,5,6,7,8,11]))
add('KR mod 12 I5a-type (reflection of I6)', 12, parts_in(12, [1,4,5,6,7,9,10]))
add('KR mod 12 I6a-type (reflection of I5)', 12, parts_in(12, [1,2,5,6,8,9,11]))
add('KR staircase 7', 12, parts_in(12, [1,3,4,6,8,9,11])); add('KR staircase 7a', 12, parts_in(12, [3,4,5,6,7,8,9]))
def identify(T, prod):
    t, p = canon(T, prod)
    k = (t, tuple(sorted(p.items())))
    if k in LIB: return LIB[k]
    c = dp_classify(t, {str(r): v for r, v in p.items()})
    if c:
        L, S = c
        return f'distinct parts with residues mod {L} in {list(S)}'
    return None
if __name__ == '__main__':
    rows = [json.loads(l) for f in sys.argv[1:] for g in sorted(glob.glob(f)) for l in open(g)]
    groups = collections.defaultdict(list)
    for r in rows: groups[r['h']].append(r)
    out = []
    for h, L in groups.items():
        r0 = L[0]; conn = any(x.get('connected', True) for x in L)
        name = identify(r0['T'], r0['prod'])
        t, p = canon(r0['T'], r0['prod'])
        out.append((name is None, conn, t, name, p, len(L), [x['spec'] for x in L if x.get('connected', True)][:2] or [L[0]['spec']]))
    out.sort(key=lambda x: (x[0], not x[1], x[2]))
    for unk, conn, t, name, p, n, ex in out:
        print(('UNIDENTIFIED ' if unk else '') + ('' if conn else '[decomposable] ') + f'period {t}: {name or p}  ({n} rules) e.g. {ex[0]}')
