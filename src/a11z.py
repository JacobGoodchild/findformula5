import sympy as sp
from collections import defaultdict
from a11 import check_window
q = sp.symbols('q')
def zgf(N, caps):
    cur = {(0,0,0): defaultdict(int, {(0,0): 1})}
    for k in range(1, N+1):
        nxt = defaultdict(lambda: defaultdict(int))
        for st, poly in cur.items():
            for f in range(0, min(2, caps.get(k, 2)) + 1):
                w = tuple((x,) for x in st) + ((f,),)
                if not check_window(k % 3, w): continue
                for (n, m), c in poly.items():
                    if n + k*f <= N: nxt[st[1:] + (f,)][(n + k*f, m + f)] += c
        cur = nxt
    tot = defaultdict(int)
    for poly in cur.values():
        for key, c in poly.items(): tot[key] += c
    return tot
N = 70
for name, caps in [('vacuum (no 1)', {1: 0}), ('A (no 2)', {2: 0}), ('B (1,2 once)', {1: 1, 2: 1})]:
    t = zgf(N, caps)
    print(name)
    for m in range(1, 6):
        s = sum(c*q**n for (n, mm), c in t.items() if mm == m)
        s = sp.expand(s * sp.prod([1 - q**j for j in range(1, 2*m+1)]))   # try (q;q)_{2m}
        s = sum(c*q**e for (e,), c in sp.Poly(s, q).terms() if e <= N - 2*m*(2*m+1)//2)
        print('  m=%d' % m, sp.factor(s) if s != 0 else 0)
