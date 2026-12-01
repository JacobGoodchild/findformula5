"""z-refined GF (z = number of parts) for a sweep8 rule; print coefficient of z^n factored, times (q^3;q^3)_n."""
import sys, json
import sympy as sp
from collections import defaultdict
q = sp.symbols('q')
def zgf(P, W, D, init, N):
    cur = {tuple(init): defaultdict(int, {(0,0):1})}
    for i in range(1, N+1):
        nxt = defaultdict(lambda: defaultdict(int))
        rs = (i - W + 1) % P
        for st, poly in cur.items():
            for f in (0,1):
                w = st + (f,)
                if w[0] and any(w[d] for d in D[rs]): continue
                for (n,k),c in poly.items():
                    if n + i*f <= N: nxt[w[1:]][(n+i*f, k+f)] += c
        cur = nxt
    tot = defaultdict(int)
    for st, poly in cur.items():
        ext = st + (0,)*(W-1); ok = True
        for k in range(1, W):
            w = ext[k-1:k-1+W]; rs = (N - W + 1 + k) % P
            if w[0] and any(w[d] for d in D[rs]): ok = False
        if ok:
            for key,c in poly.items(): tot[key] += c
    return tot
if __name__ == '__main__':
    P, W, D, init = json.loads(sys.argv[1]); N = int(sys.argv[2])
    t = zgf(P, W, [tuple(d) for d in D], tuple(init), N)
    for n in range(1, 6):
        s = sum(c*q**m for (m,k),c in t.items() if k == n)
        s = sp.expand(s * sp.prod([1 - q**(3*j) for j in range(1, n+1)]))
        s = sum(c*q**e for (e,), c in sp.Poly(s, q).terms() if e <= N)  # truncate
        print(n, sp.factor(s))
