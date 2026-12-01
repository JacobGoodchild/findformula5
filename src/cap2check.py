import sys, itertools
from sweep8 import make
from engine3 import gf
from engine import exponents, find_period, describe_product
from capcheck import prod, distinct
D = [(1,), (2,3), (1,2,3,4)]
def brute(extra, n):
    c = 0
    for l in distinct(n, n):
        S = set(l) | set(extra)
        if all(not (m + d in S) for m in S for d in D[m % 3]): c += 1
    return c
# all inits
for init in itertools.product((0,1), repeat=4):
    s = gf(make(3,5,D,init), 200)
    if s[0] != 1: continue
    b = exponents(s); T = find_period(b, maxper=66)
    print(init, T, sorted(describe_product(b,T).items()) if T else '-')
NE = int(sys.argv[1])
e = {1:1,3:1,4:-1,7:1,8:1,9:1}
p = prod(e, 12, NE)
br = [brute([], n) for n in range(31)]
s = gf(make(3,5,D,(0,0,0,0)), NE, exact=True)
print('brute q^30', 'OK' if br == p[:31] else 'FAIL', '| exact transfer q^%d' % NE, 'OK' if all(int(s[i]) == p[i] for i in range(NE+1)) else 'FAIL')
