def distinct(n, maxp):
    """distinct-part partitions of n with parts <= maxp, as decreasing tuples"""
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for r in distinct(n - p, p - 1): yield (p,) + r
def prod(expo, M, N):
    a = [1] + [0]*N
    for n in range(1, N+1):
        e = expo.get(n % M, 0)
        for _ in range(abs(e)):
            if e > 0:
                for k in range(n, N+1): a[k] += a[k-n]
            else:
                for k in range(N, n-1, -1): a[k] -= a[k-n]
    return a
