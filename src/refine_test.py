import itertools, sys, json
from refine import gf2, biv_exponents, biv_period
from sweep8 import make as make8
N, D = 90, 12
# Capparelli control: P=3,W=4, D=[(1,2),(1,2,3),(1,3)], init (1,0,0) ; x marks parts == 1 mod 3
R = make8(3, 4, [(1,2),(1,2,3),(1,3)], (1,0,0))
for m, S in [(3, {1}), (3, {2}), (3, {0}), (2, {1})]:
    F = gf2(R, N, D, lambda i: i % m in S)
    e = biv_exponents(F); T = biv_period(e, N, D, Dcheck=6)
    print('Capparelli, x marks parts mod', m, 'in', S, '-> period', T,
          '' if T is None else {(n % T, j): v for (n, j), v in e.items() if v and n <= T and j <= 3})
