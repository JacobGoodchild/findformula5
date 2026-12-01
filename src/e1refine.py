"""E1: distinct parts; m%3==0 -> m+1 not a part; m%3==1 -> m+2,m+3 not; m%3==2 -> m+1..m+4 not.
Test refinements: trivariate GF with x^{#parts ==1 mod 3} y^{#parts ==2 mod 3} vs (-xq;q^6)(-yq^2;q^6)(-q^3;q^3)."""
from collections import defaultdict
D = {0:(1,), 1:(2,3), 2:(1,2,3,4)}
N = 60
def e1_tri(N):
    # DP over sizes with state = last 4 presence bits
    cur = {(0,0,0,0): defaultdict(int, {(0,0,0):1})}
    for i in range(1, N+1):
        nxt = defaultdict(lambda: defaultdict(int))
        for st, poly in cur.items():
            for f in (0,1):
                if f:
                    # check earlier parts m=i-d present with d in D[m%3]
                    bad = False
                    for d in range(1,5):
                        m = i - d
                        if m >= 1 and st[4-d] and d in D[m % 3]: bad = True
                    if bad: continue
                nst = st[1:] + (f,)
                for (n,a,b),c in poly.items():
                    if n + i*f <= N:
                        nxt[nst][(n+i*f, a + (f and i%3==1), b + (f and i%3==2))] += c
        cur = nxt
    tot = defaultdict(int)
    for p in cur.values():
        for k,c in p.items(): tot[k] += c
    return tot
def prod_tri(N, sx, sy):
    # (-x q^{sx};q^6)(-y q^{sy};q^6)(-q^3;q^3)
    P = defaultdict(int, {(0,0,0):1})
    factors = [(n,1,0) for n in range(sx, N+1, 6)] + [(n,0,1) for n in range(sy, N+1, 6)] + [(n,0,0) for n in range(3, N+1, 3)]
    for (n,a,b) in factors:
        new = defaultdict(int, P)
        for (m,x,y),c in P.items():
            if m + n <= N: new[(m+n, x+a, y+b)] += c
        P = new
    return P
T = e1_tri(N)
for sx, sy, lab in [(1,2,'x->1mod6, y->2mod6'), (2,1,'swapped')]:
    P = prod_tri(N, sx, sy)
    keys = set(T)|set(P)
    bad = [k for k in keys if T.get(k,0) != P.get(k,0)]
    print(lab, 'trivariate MATCH to q^%d' % N if not bad else f'mismatch e.g. {sorted(bad)[:3]}')
# univariate sanity
u = [sum(c for (n,a,b),c in T.items() if n==m) for m in range(N+1)]
P = prod_tri(N,1,2); v = [sum(c for (n,a,b),c in P.items() if n==m) for m in range(N+1)]
print('univariate', 'OK' if u==v else 'FAIL')
