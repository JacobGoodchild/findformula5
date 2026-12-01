#!/usr/bin/env python3
"""Re-check every claimed identity in results/RESULTS.md numerically, from scratch, with exact integer arithmetic.
Each check uses an INDEPENDENT direct counter (written separately from the search engines) where feasible,
plus the transfer-matrix count to higher order.  Usage: python3 verify_all.py [N]"""
import sys
from collections import defaultdict
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300

def product_series(expo, M, N):
    """prod_{n>=1} (1-q^n)^{-expo[n mod M]}  (expo may be negative), exact integers."""
    a = [1] + [0] * N
    for n in range(1, N + 1):
        e = expo.get(n % M, 0)
        for _ in range(abs(e)):
            if e > 0:
                for k in range(n, N + 1): a[k] += a[k - n]
            else:
                for k in range(N, n - 1, -1): a[k] -= a[k - n]
    return a

# ---------- Result R1: two-colour mod 8 identities (proved; equivalent to GG x Little Gollnitz) ----------
def r1_count(init, N):
    """Transfer count. Colours A,B; sets S_A,S_B of positive integers. Rules: no a in S_A, b in S_B with |a-b|=1;
    no a,a' in S_A with |a-a'|=2. init=(x,y): fictitious A at 0 if x, fictitious B at 0 if y."""
    cur = {((0, 0), init): [1] + [0] * N}
    for i in range(1, N + 1):
        nxt = defaultdict(lambda: [0] * (N + 1))
        for (pm1, p0), poly in cur.items():
            for a in (0, 1):
                for b in (0, 1):
                    if a and p0[1]: continue
                    if b and p0[0]: continue
                    if a and pm1[0]: continue
                    w = i * (a + b)
                    if w > N: continue
                    tgt = nxt[(p0, (a, b))]
                    for k in range(N + 1 - w):
                        if poly[k]: tgt[k + w] += poly[k]
        cur = nxt
    tot = [0] * (N + 1)
    for poly in cur.values():
        for k in range(N + 1): tot[k] += poly[k]
    return tot

R1 = {(0, 0): {1: 2, 4: 1, 5: 1, 6: 1, 7: 1}, (0, 1): {1: 1, 2: 1, 3: 1, 4: 1, 7: 2},
      (1, 0): {1: 1, 3: 1, 4: 1, 5: 2, 6: 1}, (1, 1): {2: 1, 3: 2, 4: 1, 5: 1, 7: 1}}

# ---------- Result R2: dilated-Lebesgue (M,a) family (proved) ----------
def r2_rule(M, a, N):
    """distinct parts; forbidden pairs (Mk-a,Mk),(Mk,M(k+1)-a),(Mk-a,M(k+1)-a); other residues free. Direct DP."""
    st = {0: [1] + [0]*N}
    k = 1
    while M*k - a <= N:
        nxt = defaultdict(lambda: [0]*(N+1))
        x, y = M*k - a, M*k
        for s_, poly in st.items():
            for X in (0, 1):
                for Y in (0, 1):
                    if (X and Y) or (X and s_): continue
                    w = X*x + Y*y
                    if w > N: continue
                    tgt = nxt[1 if (X or Y) else 0]
                    for i in range(N+1-w):
                        if poly[i]: tgt[i+w] += poly[i]
        st = nxt; k += 1
    tot = [0]*(N+1)
    for p in st.values():
        for i in range(N+1): tot[i] += p[i]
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

def main():
    ok_all = True
    NN = min(N, 300)
    for M in range(2, 9):
        for a in range(1, M):
            ok = r2_rule(M, a, NN) == distinct_avoid(-a, 2*M, NN); ok_all &= ok
            if not ok: print('R2 FAIL', M, a)
    print(f'R2 (M,a) family, 2<=M<=8, all a, to q^{NN}:', 'OK' if ok_all else 'FAIL')
    for init, e in R1.items():
        c = r1_count(init, min(N, 200)); p = product_series(e, 8, min(N, 200))
        ok = c == p; ok_all &= ok
        print(f'R1 init={init}: transfer count vs product to q^{min(N,200)}:', 'OK' if ok else 'FAIL')
    print('ALL OK' if ok_all else 'SOME CHECK FAILED')
    return ok_all

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
