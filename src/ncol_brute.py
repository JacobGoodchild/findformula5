import itertools, random
from ncolour import gf_ncol
def brute(allowed, c, s, N):
    # enumerate increasing sequences of coloured parts (m,i) with wd>=c between consecutive, smallest m-i>=s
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
                    if (m - n) - (i + j) < c: continue
                rec((m, i), w + m)
    rec(None, 0)
    return cnt
preds = {'all': lambda m,i: True, 'i==m mod2': lambda m,i: (i-m) % 2 == 0, 'i odd': lambda m,i: i % 2 == 1,
         'i in {1,m}': lambda m,i: i in (1, m), 'i<=2': lambda m,i: i <= 2}
N = 24; bad = 0
for name, p in preds.items():
    for c in (0, 1, 2):
        for s in (0, 1):
            a = brute(p, c, s, N); b = [int(x) for x in gf_ncol(p, c, s, N)]
            if a != b: bad += 1; print('MISMATCH', name, c, s, a[:10], b[:10])
print('engine vs brute force:', 'all agree' if not bad else f'{bad} mismatches')
