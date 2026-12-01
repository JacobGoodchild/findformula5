"""Independent brute force for parity-dependent weighted-difference rules (no shared code with ncolour2)."""
def brute2(allowed, cth, s, N):
    cnt = [0]*(N+1)
    def rec(last, w):
        cnt[w] += 1
        lo = 1 if last is None else last[0] + 1
        for m in range(lo, N - w + 1):
            for i in range(1, m+1):
                if not allowed(m, i): continue
                if last is None:
                    if m - i < s: continue
                else:
                    n, j = last
                    if (m - n) - (i + j) < cth[(n % 2, m % 2)]: continue
                rec((m, i), w + m)
    rec(None, 0)
    return cnt
if __name__ == '__main__':
    import random, itertools
    from ncolour2 import gf_ncol2
    from ncol_sweep import SUB
    random.seed(1); bad = 0
    keys = list(SUB)
    for t in range(25):
        so, se = random.choice(keys[:-1]), random.choice(keys[:-1])
        cs = [random.randint(0, 2) for _ in range(4)]; s = random.randint(0, 2)
        cth = {(0,0): cs[0], (0,1): cs[1], (1,0): cs[2], (1,1): cs[3]}
        al = lambda m, i: SUB[so](m, i) if m % 2 else SUB[se](m, i)
        a = brute2(al, cth, s, 22); b = [int(x) for x in gf_ncol2(al, cth, s, 22)]
        if a != b: bad += 1; print('MISMATCH', so, se, cs, s)
    print('parity-dependent engine vs brute force (25 random rules, q^22):', 'all agree' if not bad else f'{bad} mismatches')
