"""Direct DP for Theorem-7.1-type rule with flexible initial conditions.
caps: dict size->max multiplicity for small sizes (default 2); fict: (f_{-2}, f_{-1}, f_0) fictitious parts."""
import numpy as np, itertools, sys
from a11 import check_window
PR = 2147483647
def count(N, caps=None, fict=(0,0,0), exact=False, mod3shift=0):
    caps = caps or {}
    dt = object if exact else np.int64
    cur = {tuple(fict): np.zeros(N+1, dtype=dt)}; cur[tuple(fict)][0] = 1
    for k in range(1, N+1):
        nxt = {}
        for st, poly in cur.items():
            for f in range(0, min(2, caps.get(k, 2)) + 1):
                if k*f > N: break
                w = tuple((x,) for x in st) + ((f,),)
                if not check_window((k + mod3shift) % 3, w): continue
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
        ok = True
        ext = list(st) + [0, 0, 0, 0]
        for j in range(1, 4):
            w = tuple((x,) for x in ext[j:j+4])
            if not check_window((N + j + mod3shift) % 3, w): ok = False
        if ok: tot = tot + poly
    return tot if exact else tot % PR
if __name__ == '__main__':
    from a11 import TARGET
    s = count(50, caps={1: 0})
    print('Thm 7.1 with no part 1 reproduces published chi(q):', [int(x) for x in s] == TARGET)
