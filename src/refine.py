"""Bivariate refinements: F(x,q) = sum over partitions in a rule of x^{stat} q^{|pi|}, stat = #parts (with multiplicity)
whose size lies in residue set S mod m.  Test whether F = prod_{n>=1, j>=0} (1 - x^j q^n)^{-e(n,j)} with e(n,j)
periodic in n (period <= TMAX) and supported on small j.   All arithmetic mod prime PR (certificates of non-product
are rigorous: unequal mod p => unequal)."""
import numpy as np
PR = 2147483647
def gf2(rule, N, D, inS):
    """rule as engine3 (single colour, vectors (f,)), inS(i)->bool; returns array [N+1][D+1] mod PR"""
    P, W, allow, check = rule['P'], rule['W'], rule['allow'], rule['check']
    init = tuple(rule['init'])
    cur = {init: np.zeros((N+1, D+1), dtype=np.int64)}; cur[init][0, 0] = 1
    cache = {}
    for i in range(1, N+1):
        rs = (i - W + 1) % P; rp = i % P; xi = 1 if inS(i) else 0
        nxt = {}
        for st, poly in cur.items():
            key = (rs, rp, st)
            tr = cache.get(key)
            if tr is None:
                tr = [(st[1:] + (v,), v[0]) for v in allow[rp] if check(rs, st + (v,))]
                cache[key] = tr
            for ns, f in tr:
                sh = i*f; dx = xi*f
                if sh > N or dx > D: continue
                arr = nxt.get(ns)
                if arr is None: arr = np.zeros((N+1, D+1), dtype=np.int64); nxt[ns] = arr
                if sh == 0: arr += poly
                else: arr[sh:, dx:] += poly[:N+1-sh, :D+1-dx]
        for a in nxt.values(): a %= PR
        cur = nxt
    W = rule['W']; zero = (0,)
    tot = np.zeros((N+1, D+1), dtype=np.int64)
    for st, poly in cur.items():
        ext = st + (zero,)*(W-1)
        if all(check((N-W+1+k) % P, ext[k-1:k-1+W]) for k in range(1, W)): tot += poly
    return tot % PR
def inv(a): return pow(int(a), PR-2, PR)
def biv_exponents(F):
    """F[b][a] coefficient of q^b x^a, F[0][0]=1, F[0][a>0]=0. Return e[n][j] (mod PR, signed)."""
    N, D = F.shape[0]-1, F.shape[1]-1
    F = F.astype(object)
    L = [None]*(N+1)
    # b*L_b = b*F_b - sum_{i=1}^{b-1} i*L_i*F_{b-i}   (polys in x, truncated deg D)
    def pmul(A, B):
        C = [0]*(D+1)
        for i, a in enumerate(A):
            if a:
                for j in range(D+1-i):
                    if B[j]: C[i+j] = (C[i+j] + a*B[j]) % PR
        return C
    for b in range(1, N+1):
        acc = [(b*int(F[b][a])) % PR for a in range(D+1)]
        for i in range(1, b):
            t = pmul([(i*c) % PR for c in L[i]], [int(v) for v in F[b-i]])
            acc = [(x - y) % PR for x, y in zip(acc, t)]
        ib = inv(b)
        L[b] = [(c*ib) % PR for c in acc]
    # L[b][a] = sum_{k | gcd(a,b)} e(b/k, a/k)/k  => e(b,a) = L[b][a] - sum_{k>1} e(b/k,a/k)/k
    e = {}
    for b in range(1, N+1):
        for a in range(D+1):
            s = L[b][a]
            from math import gcd
            g = gcd(a, b) if a else b
            for k in range(2, g+1):
                if g % k == 0 and b % k == 0 and a % k == 0:
                    s = (s - e[(b//k, a//k)]*inv(k)) % PR
            e[(b, a)] = s
    return {k: (v if v < PR//2 else v-PR) for k, v in e.items()}
def biv_period(e, N, D, TMAX=40, Dcheck=None):
    """find T such that for each j<=Dcheck, e(n,j)=e(n+T,j) for all n; and e(n,j)=0 for j > jmax (reported)"""
    if Dcheck is None: Dcheck = D
    for T in range(1, TMAX+1):
        ok = True
        for j in range(Dcheck+1):
            # only n with n+T<=N and (for safety) j small relative to n: truncation in x affects nothing for fixed j
            for n in range(1, N-T+1):
                if e[(n, j)] != e[(n+T, j)]: ok = False; break
            if not ok: break
        if ok: return T
    return None
