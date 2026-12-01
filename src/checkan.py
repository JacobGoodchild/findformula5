# check: coefficient of z^n in A(z) (blocks X_k=Mk-a, Y_k=Mk) equals p^{n(n+1)/2} (-q^{-a};p)_n/(p;p)_n, p=q^M
import sympy as sp
q = sp.symbols('q')
def A_coeffs(M, a, N, nmax):
    # DP over blocks with z-degree
    from collections import defaultdict
    st = {0: {(0,0):1}}
    k = 1
    while M*k - a <= N:
        nxt = defaultdict(lambda: defaultdict(int))
        for s, poly in st.items():
            for X in (0,1):
                for Y in (0,1):
                    if (X and Y) or (X and s): continue
                    w = X*(M*k-a) + Y*M*k
                    for (e, n), c in poly.items():
                        if e + w <= N: nxt[1 if X or Y else 0][(e+w, n+X+Y)] += c
        st = nxt; k += 1
    tot = defaultdict(int)
    for p in st.values():
        for key, c in p.items(): tot[key] += c
    return [sum(c*q**e for (e, n), c in tot.items() if n == m) for m in range(nmax+1)]
N = 80
for M, a in [(3,1),(3,2),(4,1),(4,3),(5,2)]:
    co = A_coeffs(M, a, N, 4)
    ok = True
    for n in range(5):
        p = q**M
        f = p**(n*(n+1)//2) * sp.prod([(1 + q**(-a) * p**j) for j in range(n)]) / sp.prod([(1 - p**j) for j in range(1, n+1)])
        ser = sp.series(f, q, 0, N+1).removeO()
        if sp.expand(ser - co[n]) != 0: ok = False
    print(M, a, 'a_n formula OK (n<=4, q^%d)' % N if ok else 'MISMATCH')
