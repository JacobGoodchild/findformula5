"""Fast size-by-size engine for Nandi-type rules (gap-based, with one non-local forbidden gap pattern).
Rule parameters (dict):
 c      : max multiplicity
 G1     : set of forbidden gaps between consecutive parts (e.g. {1})
 T2     : lambda_i - lambda_{i+2} >= T2
 T3     : lambda_i - lambda_{i+3} >= T3 (0 = none)
 ties   : dict t -> list of bans; a ban is (which, parity) with which in {'g','gl'} meaning the gap g=lambda_i-lambda_{i+1}
          (or gl=lambda_{i+1}-lambda_{i+2}) is 0 is forbidden when lambda_i - lambda_{i+2} == t and (parity is None or
          lambda_i % 2 == parity)
 pat    : None or (x, y): forbid contiguous gap block (x, y*, x, 0) read from the largest part down
 small  : dict size -> max multiplicity (initial conditions), forbid_run: None or (x,y) to forbid smallest parts forming
          (y, y, ..., y, x) gaps from part y0 (Nandi N3-type), ignored here.
GF mod PR to q^N. State: (d = distance from last part to current size (capped), gl, gll (last two gaps, capped), auto)."""
import numpy as np
PR = 2147483647
CAP = 8
def make_auto(pat):
    # reversed pattern read ascending: 0, x, y*, x  -> states 0 start, 1 seen 0, 2 seen 0 x (y*) ; reject on x from 2
    if pat is None: return None
    x, y = pat
    def step(a, g):
        if a == 2:
            if g == y: return 2
            if g == x: return -1
        if a == 1 and g == x: return 2
        if g == 0: return 1
        return 0
    return step
def ok_part(R, i, g, gl, gll):
    """adding part of size i (= lambda_i, the largest so far) with gap g to previous part; gl, gll previous gaps"""
    if g in R['G1']: return False
    t2 = g + gl
    if t2 < R['T2']: return False
    for which, par in R['ties'].get(t2, []):
        if par is None or i % 2 == par:
            if (which == 'g' and g == 0) or (which == 'gl' and gl == 0): return False
    if R['T3'] and g + gl + gll < R['T3']: return False
    return True
def gf_n(R, N):
    step = make_auto(R.get('pat'))
    BIG = CAP
    cur = {(BIG, BIG, BIG, 0): np.zeros(N+1, dtype=np.int64)}
    cur[(BIG, BIG, BIG, 0)][0] = 1
    for i in range(1, N+1):
        nxt = {}
        cap_i = R['small'].get(i, R['c'])
        for (d, gl, gll, a), poly in cur.items():
            # f = 0
            key = (min(d+1, BIG), gl, gll, a)
            arr = nxt.get(key)
            if arr is None: arr = np.zeros(N+1, dtype=np.int64); nxt[key] = arr
            arr += poly
            # f >= 1
            g_, gl_, gll_, a_ = d, gl, gll, a
            okc = True
            for f in range(1, cap_i + 1):
                g = g_ if f == 1 else 0
                if not ok_part(R, i, g, gl_, gll_): break
                if step:
                    a_ = step(a_, min(g, BIG))
                    if a_ < 0: break
                gll_, gl_ = gl_, min(g, BIG)
                if i*f > N: break
                key = (1, gl_, gll_, a_)
                arr = nxt.get(key)
                if arr is None: arr = np.zeros(N+1, dtype=np.int64); nxt[key] = arr
                arr[i*f:] += poly[:N+1-i*f]
        for v in nxt.values(): v %= PR
        cur = nxt
    tot = np.zeros(N+1, dtype=np.int64)
    for v in cur.values(): tot += v
    return tot % PR
NANDI = dict(c=2, G1={1}, T2=3, T3=0, ties={3: [('g', None), ('gl', 1)], 4: [('g', 1), ('gl', 1)]}, pat=(3, 2))
if __name__ == '__main__':
    from engine import exponents
    from census8 import period_mod_p
    N = 140
    for name, small in [('N1', {1: 0}), ('N2', {1: 1, 2: 1, 3: 1})]:
        R = dict(NANDI, small=small)
        s = gf_n(R, N); b = exponents([int(x) for x in s]); T = period_mod_p(b)
        print(name, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items()) if T else [int(x) for x in s[:20]])
