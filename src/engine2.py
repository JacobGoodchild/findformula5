"""Generalised engine: per-residue lists of linear window constraints.
rule = dict(P, W, cons, allow, init)
 cons[r] = list of (c, K), c a tuple of length W; applies to windows f_i..f_{i+W-1} with i%P==r
 allow[r] = tuple of allowed frequencies of part i with i%P==r
 init = fictitious (f_{2-W},...,f_0)
"""
import numpy as np
PR = 2147483647

def violates(cl, w):
    """constraint: (c, K) linear on frequencies, or (c, K, 'ind') linear on indicators [f>0]"""
    for con in cl:
        c, K = con[0], con[1]
        if len(con) > 2 and con[2] == 'ge':
            # c = thresholds; banned if w[j] >= c[j] for all j with c[j] > 0 (K ignored)
            if all(x >= t for t, x in zip(c, w) if t > 0): return True
            continue
        if len(con) > 2 and con[2] == 'ind':
            if sum(cj for cj, x in zip(c, w) if x) > K: return True
        elif sum(cj * x for cj, x in zip(c, w)) > K: return True
    return False

def gf(rule, N, exact=False):
    P, W, cons, allow, init = rule['P'], rule['W'], rule['cons'], rule['allow'], tuple(rule['init'])
    dtype = object if exact else np.int64
    cur = {init: np.zeros(N + 1, dtype=dtype)}
    cur[init][0] = 1
    for i in range(1, N + 1):
        nxt = {}
        cl = cons[(i - W + 1) % P]
        for st, poly in cur.items():
            for f in allow[i % P]:
                sh = i * f
                if sh > N: break
                w = st + (f,)
                if violates(cl, w):
                    continue
                ns = w[1:]
                arr = nxt.get(ns)
                if arr is None:
                    arr = np.zeros(N + 1, dtype=dtype); nxt[ns] = arr
                if sh == 0: arr += poly
                else: arr[sh:] += poly[:N + 1 - sh]
        if not exact:
            for a in nxt.values(): a %= PR
        cur = nxt
    tot = np.zeros(N + 1, dtype=dtype)
    for st, poly in cur.items():
        ext = st + (0,) * (W - 1)
        ok = True
        for k in range(1, W):
            cl = cons[(N - W + 1 + k) % P]
            w = ext[k - 1:k - 1 + W]
            if violates(cl, w):
                ok = False; break
        if ok: tot = tot + poly
    if not exact: tot %= PR
    return tot
