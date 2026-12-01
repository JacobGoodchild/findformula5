# Verify the (M,a) family: distinct parts; forbidden pairs (Mk-a, Mk), (Mk, M(k+1)-a), (Mk-a, M(k+1)-a), k>=1
# (parts Mk-a need Mk-a>=1). Claim: equinumerous with distinct parts not == -a (mod 2M).
import sys
from collections import defaultdict
def count_rule(M, a, N):
    # DP over k = 1,2,...: at each block k decide X_k=Mk-a and Y_k=Mk (others free: handled by product)
    # state: whether block k-1 had X or Y present (any)
    st = {0: [1] + [0]*N}
    k = 1
    while M*k - a <= N:
        nxt = defaultdict(lambda: [0]*(N+1))
        x, y = M*k - a, M*k
        for s, poly in st.items():
            for X in (0,1):
                for Y in (0,1):
                    if X and Y: continue
                    if X and s: continue        # X_k forbidden after X_{k-1} or Y_{k-1}
                    w = X*x + Y*y
                    if w > N: continue
                    tgt = nxt[1 if (X or Y) else 0]
                    for i in range(N+1-w):
                        if poly[i]: tgt[i+w] += poly[i]
        st = nxt; k += 1
    tot = [0]*(N+1)
    for p in st.values():
        for i in range(N+1): tot[i] += p[i]
    # multiply by free residues: distinct parts n with n % M not in {0, M-a}
    for n in range(1, N+1):
        if n % M not in (0, (M - a) % M):
            for i in range(N, n-1, -1): tot[i] += tot[i-n]
    return tot
def distinct_avoid(r, mod, N):
    a = [1] + [0]*N
    for n in range(1, N+1):
        if n % mod != r % mod:
            for i in range(N, n-1, -1): a[i] += a[i-n]
    return a
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
bad = 0
for M in range(2, 9):
    for a in range(1, M):
        ok = count_rule(M, a, N) == distinct_avoid(-a, 2*M, N)
        bad += not ok
        if not ok: print('FAIL', M, a)
print('family (M,a), 2<=M<=8: all OK to q^%d' % N if not bad else 'failures')
