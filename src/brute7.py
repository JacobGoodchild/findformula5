# Independent brute-force check of the plain-language rule (no engine code).
from collections import Counter
def parts(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for rest in parts(n - p, p): yield (p,) + rest
def inA(l, zero_mult):
    f = Counter(l); f[0] = zero_mult
    for j, m in f.items():
        if m == 0: continue
        if j > 0 and m > 3: return False
        if f.get(j+1, 0) and not (m == 1 and f[j+1] == 1): return False
        if f.get(j+2, 0) and (m == 3 or f[j+2] == 3): return False
    return True
def prod(res, M, N):
    a = [1] + [0]*N
    for n in range(1, N+1):
        if n % M in res:
            for k in range(n, N+1): a[k] += a[k-n]
    return a
N = 45
for zm, res in [(1, {1,3,4,6,8,9,11}), (3, {3,4,5,6,7,8,9})]:
    c = [sum(1 for l in parts(n) if inA(l, zm)) for n in range(N+1)]
    p = prod(res, 12, N)
    print('zero mult', zm, 'match' if c == p else 'MISMATCH', c[:20])
