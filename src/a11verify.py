import sys
from collections import Counter
from a11dp import count
from partutil import prod
def parts(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for r in parts(n - p, p): yield (p,) + r
def forbidden_patterns(k):
    """literal list of forbidden sub-partitions (2)-(11) of Thm 7.1 for given k (multisets)"""
    P = [(k, k, k)]                                   # (2) three equal parts
    P += [(k, k, k-1), (k, k-1, k-1)]                 # (3),(4)
    if k % 3 != 1: P += [(k, k-1, k-2), (k, k, k-2), (k, k-2, k-2)]   # (5),(6),(7)
    if k % 3 == 2: P += [(k, k-2, k-3)]               # (8)
    if k % 3 == 1: P += [(k, k-1, k-3)]               # (9)
    if k % 3 != 0: P += [(k, k, k-3), (k, k-3, k-3)]  # (10),(11)
    return [Counter(p) for p in P if min(p) >= 1]
def admissible(l):
    c = Counter(l)
    for k in set(l):
        for pat in forbidden_patterns(k):
            if all(c[v] >= m for v, m in pat.items()): return False
    return True
cases = [('no part 1', lambda l: 1 not in l, {1:0}, {r:1 for r in (2,3,4,5,11,12,13,14)}, 16),
         ('no part 2', lambda l: 2 not in l, {2:0}, {r:1 for r in (1,4,6,7,9,10,12,15)}, 16),
         ('1,2 at most once', lambda l: l.count(1) <= 1 and l.count(2) <= 1, {1:1, 2:1}, {1:1}, 2)]
NB = 34; NE = int(sys.argv[1])
for name, init, caps, e, M in cases:
    b = [sum(1 for l in parts(n) if init(l) and admissible(l)) for n in range(NB+1)]
    p = prod(e, M, max(NE, NB))
    s = count(NE, caps=caps, exact=True)
    print(f'{name:18s} brute force (literal sub-multiset patterns) to q^{NB}:', 'MATCH' if b == p[:NB+1] else 'FAIL',
          f'| exact transfer to q^{NE}:', 'MATCH' if all(int(s[i]) == p[i] for i in range(NE+1)) else 'FAIL')
