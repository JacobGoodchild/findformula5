"""Coloured/overpartition engine with precomputed transition tables.
rule = dict(P, W, allow, check, init)
  allow[r]: list of vectors (tuples) allowed at sizes i with i%P==r; weight of vector v at size i is i*sum(v)
  check(r, window) -> bool  : window = tuple of W vectors (v_i..v_{i+W-1}), window starting index has residue r.
  init: tuple of W-1 fictitious vectors for sizes 2-W..0
"""
import numpy as np
PR = 2147483647

def build_tables(rule):
    P, W, allow, check = rule['P'], rule['W'], rule['allow'], rule['check']
    zero = tuple(0 for _ in allow[0][0])
    # states: tuples of W-1 vectors; enumerate reachable states lazily
    return P, W, allow, check, zero

def gf(rule, N, exact=False):
    P, W, allow, check, zero = build_tables(rule)
    init = tuple(rule['init'])
    dtype = object if exact else np.int64
    cur = {init: np.zeros(N + 1, dtype=dtype)}; cur[init][0] = 1
    cache = {}
    for i in range(1, N + 1):
        r_start = (i - W + 1) % P; r_part = i % P
        nxt = {}
        for st, poly in cur.items():
            key = (r_start, r_part, st)
            tr = cache.get(key)
            if tr is None:
                tr = []
                for v in allow[r_part]:
                    w = st + (v,)
                    if check(r_start, w):
                        tr.append((w[1:], sum(v)))
                cache[key] = tr
            for ns, m in tr:
                sh = i * m
                if sh > N: continue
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
        ext = st + (zero,) * (W - 1)
        if all(check((N - W + 1 + k) % P, ext[k - 1:k - 1 + W]) for k in range(1, W)):
            tot = tot + poly
    if not exact: tot %= PR
    return tot
