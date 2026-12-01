from engine import exponents_exact, find_period, describe_product
def series_from_factors(factors, N):
    # factors: list of (exponent e, n) meaning (1-q^n)^e ; build from per-n exponent function
    a = [1] + [0]*N
    for n, e in factors:
        for _ in range(abs(e)):
            if e < 0:
                for k in range(n, N+1): a[k] += a[k-n]
            else:
                for k in range(N, n-1, -1): a[k] -= a[k-n]
    return a
def slater_form(M, b, N):
    f = []
    for n in range(1, N+1):
        e = 0
        if n % 2 == 1: e += 1                     # (q;q^2)
        if n % 2 == 0: e -= 1                     # 1/(q^2;q^2)
        r = n % M
        if r in (2*b % M, (M-2*b) % M, 0): e += (1 if r != 0 else 1)
        if r in (b, M-b): e -= 1
        if e: f.append((n, e))
    return series_from_factors(f, N)
N = 200
for M in (12, 14, 16, 18):
    for b in range(1, M//2):
        s = slater_form(M, b, N); bb = exponents_exact(s); T = find_period(bb, maxper=60)
        print(M, b, T, sorted(describe_product(bb, T).items()) if T else None)
