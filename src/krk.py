"""Candidate k-family generalising Kanade-Russell I1 (k=2, mod 9) and I5 (k=3, mod 12):
f_m+f_{m+1}+f_{m+2} <= k ; if f_m+f_{m+1} == k then k*m + f_{m+1} == c (mod 3). Init: fictitious (f_{-1}, f_0)."""
import itertools, sys
from engine3 import gf
from engine import exponents
from census8 import period_mod_p
def make(k, c, init):
    def chk(r, w):
        f0, f1, f2 = w[0][0], w[1][0], w[2][0]
        if f0 + f1 + f2 > k: return False
        if f0 + f1 == k and (k*r + f1 - c) % 3: return False
        return True
    return dict(P=3, W=3, allow=[[(x,) for x in range(k+1)]]*3, check=chk, init=((init[0],), (init[1],)))
if __name__ == '__main__':
    N = 200
    for k in range(2, 7):
        for c in range(3):
            for init in itertools.product(range(k+1), repeat=2):
                if sum(init) > k: continue
                s = gf(make(k, c, init), N)
                if s[0] != 1 or all(int(x) == 0 for x in s[1:]): continue
                b = exponents(s); T = period_mod_p(b)
                if T: print('k=%d c=%d init=%s  period %d  prod %s' % (k, c, init, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items())), flush=True)
