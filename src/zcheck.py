from twocol import gf2
from collections import defaultdict
N = 40
def qpoch_series(N):
    pass
# series in (q, z): dict (n, k)->coef ; truncated at q^N
def mul(A, B):
    C = defaultdict(int)
    for (n1,k1),a in A.items():
        for (n2,k2),b in B.items():
            if n1+n2 <= N: C[(n1+n2,k1+k2)] += a*b
    return C
def ser_poly(coeffs):  # dict n->c with k=0
    return {(n,0):c for n,c in coeffs.items()}
def inv_qpoch_terms(base_exps):  # 1/prod (1-q^e)
    a = [1]+[0]*N
    for e in base_exps:
        if e <= 0: raise
        for k in range(e, N+1): a[k] += a[k-e]
    return a
def gg_type(lin, shift):
    # sum_n z^n q^{n^2+lin*n} (-q^{shift};q^2)_n/(q^2;q^2)_n
    S = defaultdict(int)
    n = 0
    while n*n + lin*n + min(0, shift)*n <= N + 5 or n < 3:
        if n*n + lin*n > N + 2*n + 5 and n > 3: break
        # numerator poly prod_{j<n}(1+q^{shift+2j}) ; may have q^{-1} when shift=-1
        num = {0:1}
        for j in range(n):
            e = shift + 2*j
            new = defaultdict(int)
            for d,c in num.items():
                new[d] += c; new[d+e] += c
            num = new
        den = inv_qpoch_terms([2*(j+1) for j in range(n)])
        base = n*n + lin*n
        for d,c in num.items():
            for m in range(N+1):
                t = base + d + m
                if 0 <= t <= N and den[m]: S[(t,n)] += c*den[m]
        n += 1
        if n > 12: break
    return S
GG1 = gg_type(0, 1); GG2 = gg_type(2, 1); LG1 = gg_type(1, -1); LG2 = gg_type(1, 1)
for init, (X, Y) in {(0,0):(GG1,LG1), (0,1):(GG1,LG2), (1,0):(LG1,GG2), (1,1):(GG2,LG2)}.items():
    P = mul(X, Y)
    t = gf2(init, N)
    T = defaultdict(int)
    for (n, za, zb), c in t.items(): T[(n, za+zb)] += c
    keys = set(k for k in P if P[k]) | set(k for k in T if T[k])
    bad = [k for k in keys if P.get(k,0) != T.get(k,0)]
    tot_ok = all(sum(v for (n,k),v in P.items() if n==m) == sum(v for (n,k),v in T.items() if n==m) for m in range(N+1))
    print(init, 'z-refined match' if not bad else f'z-refined MISMATCH e.g. {sorted(bad)[:4]}', '| q-only match' if tot_ok else '| q-only MISMATCH')
