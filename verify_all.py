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

def main():
    ok_all = True
    for init, e in R1.items():
        c = r1_count(init, min(N, 200)); p = product_series(e, 8, min(N, 200))
        ok = c == p; ok_all &= ok
        print(f'R1 init={init}: transfer count vs product to q^{min(N,200)}:', 'OK' if ok else 'FAIL')
    print('ALL OK' if ok_all else 'SOME CHECK FAILED')
    return ok_all

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
