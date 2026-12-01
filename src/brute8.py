# independent brute force for the 2-colour mod 8 rule. A 2-coloured partition = (set SA, set SB) of positive ints.
# Rules: no a in SA, b in SB with |a-b|=1 ; no a,a' in SA with |a-a'|=2.
# init (x,y): fictitious A at 0 if x, fictitious B at 0 if y.
from itertools import combinations
def distinct_parts(n, maxp):
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for r in distinct_parts(n - p, p - 1): yield (p,) + r
def count(n, x, y):
    c = 0
    for k in range(n+1):
        for SA in distinct_parts(k, k):
            A = set(SA) | ({0} if x else set())
            if any(a+2 in A for a in A): continue
            for SB in distinct_parts(n-k, n-k):
                B = set(SB) | ({0} if y else set())
                if any((a+1 in B) or (a-1 in B) for a in A): continue
                c += 1
    return c
def prod(expo, M, N):
    a = [1] + [0]*N
    for n in range(1, N+1):
        for _ in range(expo.get(n % M, 0)):
            for k in range(n, N+1): a[k] += a[k-n]
    return a
N = 32
cases = {(0,1): {1:1,2:1,3:1,4:1,7:2}, (1,0): {1:1,3:1,4:1,5:2,6:1}, (0,0): {1:2,4:1,5:1,6:1,7:1}, (1,1): {2:1,3:2,4:1,5:1,7:1}}
for init, e in cases.items():
    c = [count(n, *init) for n in range(N+1)]
    p = prod(e, 8, N)
    print(init, 'match' if c == p else 'MISMATCH', c[:16])
