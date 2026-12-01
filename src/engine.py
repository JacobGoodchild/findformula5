"""Core engine: generating functions of 'periodic frequency-window' partition rules,
and detection of infinite-product forms.

A partition is encoded by its frequency sequence f_1, f_2, ... (f_i = multiplicity of part i).
A RULE consists of
  P      : period (rules depend on i mod P)
  W      : window length
  win[r] : (c, K) for windows starting at index i with i % P == r: sum_j c[j]*f_{i+j} <= K
           (c is a tuple of length W of nonneg ints; K=None means no condition)
  allow[r]: allowed frequencies for part i with i % P == r (tuple of ints)
  init   : tuple of fictitious frequencies (f_{1-W+1},...,f_0), i.e. W-1 values, imposing
           initial conditions like Gordon's i parameter. Index 0 has residue 0.
Counting is done modulo a prime for screening; exact (python ints) for verification.
"""
import numpy as np
from itertools import product as iproduct

PR = 2147483647  # 2^31-1

def gf_rule(rule, N, exact=False):
    P, W, win, allow, init = rule['P'], rule['W'], rule['win'], rule['allow'], rule['init']
    maxf = max(max(a) for a in allow)
    dtype = object if exact else np.int64
    # state: tuple of last W-1 frequencies (f_{i-W+2},...,f_i)
    init = tuple(init)
    assert len(init) == W - 1
    cur = {init: np.zeros(N + 1, dtype=dtype)}
    cur[init][0] = 1
    for i in range(1, N + 1):
        nxt = {}
        r_allow = allow[i % P]
        start = i - W + 1  # index of window start
        c, K = win[start % P]
        for st, poly in cur.items():
            for f in r_allow:
                if i * f > N:
                    break
                if K is not None:
                    s = c[-1] * f
                    for j in range(W - 1):
                        s += c[j] * st[j]
                    if s > K:
                        continue
                ns = st[1:] + (f,) if W > 1 else ()
                sh = i * f
                if ns in nxt:
                    arr = nxt[ns]
                else:
                    arr = np.zeros(N + 1, dtype=dtype)
                    nxt[ns] = arr
                if sh == 0:
                    arr += poly
                else:
                    arr[sh:] += poly[:N + 1 - sh]
                if not exact:
                    arr %= PR
        cur = nxt
    tot = np.zeros(N + 1, dtype=dtype)
    # final check: windows involving trailing zeros: with nonneg c and window sums already
    # checked including f_N, windows starting > N-W+1 involve zeros beyond N; their sums are
    # partial sums of earlier-checked windows only if c is monotone... check explicitly.
    for st, poly in cur.items():
        ok = True
        ext = list(st) + [0] * (W - 1)
        for k in range(1, W):  # windows starting at N-W+1+k
            startk = N - W + 1 + k
            c, K = win[startk % P]
            if K is None: continue
            s = sum(c[j] * ext[k - 1 + j] for j in range(W))
            if s > K: ok = False; break
        if ok:
            tot = tot + poly
    if not exact:
        tot %= PR
    return tot

def inv_mod(a):
    return pow(int(a), PR - 2, PR)

def exponents(series, M=None):
    """Given F = 1 + ..., return b_1..b_M with F = prod (1-q^n)^{-b_n}, computed mod PR,
    returned as signed ints in (-PR/2, PR/2)."""
    a = [int(x) % PR for x in series]
    N = len(a) - 1
    if M is None: M = N
    if a[0] != 1: return None
    # c_m = coefficients of q F'/F: F * C = qF'  => sum_{k} a_k c_{m-k} = m a_m
    c = [0] * (M + 1)
    for m in range(1, M + 1):
        s = m * a[m]
        for k in range(1, m):
            s -= a[k] * c[m - k]
        c[m] = s % PR
    b = [0] * (M + 1)
    db = [0] * (M + 1)  # d*b_d
    for m in range(1, M + 1):
        s = c[m]
        d = 1
        # subtract sum over proper divisors
        for d in range(1, m // 2 + 1):
            if m % d == 0:
                s -= db[d]
        db[m] = s % PR
        b[m] = db[m] * inv_mod(m) % PR
    out = [x if x < PR // 2 else x - PR for x in b]
    return out

def exponents_exact(series, M=None):
    """Exact version over integers (series python ints)."""
    a = [int(x) for x in series]
    N = len(a) - 1
    if M is None: M = N
    assert a[0] == 1
    c = [0] * (M + 1)
    for m in range(1, M + 1):
        s = m * a[m]
        for k in range(1, m):
            s -= a[k] * c[m - k]
        c[m] = s
    db = [0] * (M + 1); b = [0] * (M + 1)
    for m in range(1, M + 1):
        s = c[m] - sum(db[d] for d in range(1, m // 2 + 1) if m % d == 0)
        db[m] = s
        assert s % m == 0, ("non-integer exponent", m)
        b[m] = s // m
    return b

def find_period(b, maxper=None, minreps=3):
    """b[1..M]; find smallest period T such that b[n]=b[n+T] for all 1<=n<=M-T,
    requiring M >= minreps*T. Returns T or None. Also ensures exponents bounded small."""
    M = len(b) - 1
    if maxper is None: maxper = M // minreps
    if max(abs(x) for x in b[1:]) > 50: return None
    for T in range(1, maxper + 1):
        if all(b[n] == b[n + T] for n in range(1, M - T + 1)):
            return T
    return None

def describe_product(b, T):
    """Return dict residue->exponent for one period (residues 1..T, T meaning 0)."""
    return {r % T: b[r] for r in range(1, T + 1) if b[r] != 0}
