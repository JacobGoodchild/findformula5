"""Exact bivariate (z = number of parts) GF for the 2-colour mod-8 rule, via transfer system."""
import sympy as sp
q, z = sp.symbols('q z')
def gf2(init0, N, mark='total'):
    # state = (content at i-1, content at i); content = (a,b) in {0,1}^2
    # returns dict: coefficient polynomials in z for each q^n, n<=N, as list of dicts {zpow: count}
    from collections import defaultdict
    cur = {((0,0), tuple(init0)): {(0,0): 1}}  # key: (zA,zB) -> {weight: count}; store as dict (n, za, zb) -> count
    cur = {((0,0), tuple(init0)): {(0,0,0): 1}}
    for i in range(1, N+1):
        nxt = defaultdict(lambda: defaultdict(int))
        for (pm1, p0), poly in cur.items():
            for a in (0,1):
                for b in (0,1):
                    # bans: A at i with B at i-1 ; B at i with A at i-1 ; A at i with A at i-2
                    if a and p0[1]: continue
                    if b and p0[0]: continue
                    if a and pm1[0]: continue
                    w = i*(a+b)
                    for (n, za, zb), c in poly.items():
                        if n + w <= N:
                            nxt[(p0, (a,b))][(n+w, za+a, zb+b)] += c
        cur = nxt
    tot = defaultdict(int)
    for poly in cur.values():
        for k, c in poly.items(): tot[k] += c
    return tot
if __name__ == '__main__':
    N = 40
    t = gf2((0,0), N)
    # coefficient of z^m (total parts) as q-series
    for m in range(0, 6):
        ser = sum(c * q**n for (n, za, zb), c in t.items() if za + zb == m)
        print(m, sp.factor(ser) if m < 2 else ser.as_poly(q).all_coeffs()[::-1][:N+1])
