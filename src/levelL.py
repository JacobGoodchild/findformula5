"""Level-L generalisation of Thm 7.1 rule:
(a) f_k+f_{k-1}<=L ; (b) k!=1 mod 3: f_k,f_{k-2}>=1 => f_k+f_{k-1}+f_{k-2}<=L ;
(c) k==2: f_k,f_{k-3}>=1 => f_k+f_{k-2}+f_{k-3}<=L ; (d) k==1: f_k,f_{k-3}>=1 => f_k+f_{k-1}+f_{k-3}<=L."""
import numpy as np, itertools, sys
from multiprocessing import Pool
PR = 2147483647
def ok(L, k, a3, a2, a1, a0):
    k %= 3
    if a0 + a1 > L: return False
    if k != 1 and a0 and a2 and a0 + a1 + a2 > L: return False
    if k == 2 and a0 and a3 and a0 + a2 + a3 > L: return False
    if k == 1 and a0 and a3 and a0 + a1 + a3 > L: return False
    return True
def count(L, N, caps=None, exact=False):
    caps = caps or {}
    dt = object if exact else np.int64
    cur = {(0,0,0): np.zeros(N+1, dtype=dt)}; cur[(0,0,0)][0] = 1
    for k in range(1, N+1):
        nxt = {}
        for st, poly in cur.items():
            for f in range(0, min(L, caps.get(k, L)) + 1):
                if k*f > N: break
                if not ok(L, k, st[0], st[1], st[2], f): continue
                ns = st[1:] + (f,)
                arr = nxt.get(ns)
                if arr is None: arr = np.zeros(N+1, dtype=dt); nxt[ns] = arr
                if f == 0: arr += poly
                else: arr[k*f:] += poly[:N+1-k*f]
        if not exact:
            for a in nxt.values(): a %= PR
        cur = nxt
    tot = np.zeros(N+1, dtype=dt)
    for st, poly in cur.items():
        ext = list(st) + [0, 0, 0, 0]
        if all(ok(L, N + j, *ext[j-1:j+3]) for j in range(1, 4)): tot = tot + poly
    return tot if exact else tot % PR
if __name__ == '__main__':
    from a11dp import count as c71
    for caps in ({1: 0}, {2: 0}, {1: 1, 2: 1}, {}):
        a = count(2, 80, caps); b = c71(80, caps=caps)
        print('L=2 reformulation == Thm 7.1 rule, caps', caps, ':', all(int(x) == int(y) for x, y in zip(a, b)))
