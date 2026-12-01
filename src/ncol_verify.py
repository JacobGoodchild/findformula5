import sys
from ncolour import gf_ncol
from partutil import prod
N = int(sys.argv[1])
P = lambda par: (lambda m, i: (i - m) % 2 == par)
cases = {
 'A: i!=m(2), wd>=1 -> +-2,3,4,5 mod 16': (P(1), 1, 0, {2:1,3:1,4:1,5:1,11:1,12:1,13:1,14:1}, 16),
 'B: i==m(2), wd>=0 -> odd + (+-4 mod 20)': (P(0), 0, 0, {r:1 for r in (1,3,4,5,7,9,11,13,15,16,17,19)}, 20),
 'C: i!=m(2), wd>=0 -> +-2..7 mod 20': (P(1), 0, 0, {r:1 for r in (2,3,4,5,6,7,13,14,15,16,17,18)}, 20),
 'D: i==m(2), wd>=1 -> odd parts': (P(0), 1, 0, {1:1}, 2),
 'AA Thm18 (check)': (lambda m,i: True, 1, 0, {r:1 for r in range(10) if r not in (0,4,6)}, 10),
 'AA Thm19 (check)': (lambda m,i: True, 0, 0, {r:1 for r in range(14) if r not in (0,6,8)}, 14),
}
for name, (al, c, s, e, M) in cases.items():
    g = gf_ncol(al, c, s, N, exact=True); p = prod(e, M, N)
    print(name, '| exact to q^%d:' % N, 'MATCH' if all(int(g[k]) == p[k] for k in range(N+1)) else 'FAIL')
