# independent brute-force + exact transfer check of the C-family (distinct parts, residue-dependent forbidden gaps)
import sys
from sweep8 import make
from engine3 import gf
from partutil import distinct, prod
def brute(D, extra, n):
    c = 0
    for l in distinct(n, n):
        S = set(l) | set(extra)
        if all(not (m + d in S) for m in S for d in D[m % 3]): c += 1
    return c
CASES = [
 ('C1',  {0:(2,), 1:(), 2:(1,3)}, [],  {1:1,3:1,7:1,9:1,10:1}, (0,0,0)),
 ('C1b', {0:(2,), 1:(), 2:(1,3)}, [0], {1:1,2:-1,3:1,4:1,5:1,7:1,8:-1,9:1,11:1}, (0,0,1)),
 ('C2',  {0:(1,), 1:(2,3), 2:()}, [-2],{2:1,3:1,5:1,9:1,11:1}, (1,0,0)),
 ('C2b', {0:(1,), 1:(2,3), 2:()}, [],  {1:1,3:1,4:-1,5:1,7:1,8:1,9:1,10:-1,11:1}, (0,0,0)),
]
if __name__ == '__main__':
    NB = 30; NE = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    for name, D, extra, expo, init in CASES:
        b = [brute(D, extra, n) for n in range(NB+1)]
        p = prod(expo, 12, NE)
        s = gf(make(3, 4, [D[0], D[1], D[2]], init), NE, exact=True)
        print(name, 'brute(q^%d):' % NB, 'OK' if b == p[:NB+1] else 'FAIL', '| transfer exact(q^%d):' % NE,
              'OK' if all(int(s[i]) == p[i] for i in range(NE+1)) else 'FAIL')
