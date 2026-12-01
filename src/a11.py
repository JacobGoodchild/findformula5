"""Theorem 7.1 (arXiv:2511.12284) conditions for the (2,1)-specialised A1(1) level-2 vacuum module, as frequency rules.
Window of 4 sizes (k-3..k), period 3 in k. Forbidden sub-multisets (anywhere):
(2) f_k<=2 ; (3) f_k>=2,f_{k-1}>=1 ; (4) f_k>=1,f_{k-1}>=2 ; (5) k!=1(3): f_k,f_{k-1},f_{k-2}>=1 ;
(6) k!=1: f_k>=2,f_{k-2}>=1 ; (7) k!=1: f_k>=1,f_{k-2}>=2 ; (8) k==2: f_k,f_{k-2},f_{k-3}>=1 ;
(9) k==1: f_k,f_{k-1},f_{k-3}>=1 ; (10) k!=0: f_k>=2,f_{k-3}>=1 ; (11) k!=0: f_k>=1,f_{k-3}>=2.   (1) initial: no part 1."""
from engine3 import gf
def check_window(r_start, w):
    # w = (f_{k-3}, f_{k-2}, f_{k-1}, f_k), k = r_start + 3 (mod 3 same as r_start)
    a3, a2, a1, a0 = [v[0] for v in w]
    k = r_start % 3
    if a0 >= 2 and a1 >= 1: return False
    if a0 >= 1 and a1 >= 2: return False
    if k != 1 and a0 and a1 and a2: return False
    if k != 1 and a0 >= 2 and a2 >= 1: return False
    if k != 1 and a0 >= 1 and a2 >= 2: return False
    if k == 2 and a0 and a2 and a3: return False
    if k == 1 and a0 and a1 and a3: return False
    if k != 0 and a0 >= 2 and a3 >= 1: return False
    if k != 0 and a0 >= 1 and a3 >= 2: return False
    return True
def make(init=(0,0,0), extra=None):
    # engine3: window starting at index i has residue (i mod P); our k = start+3 => k mod 3 = start mod 3
    def chk(r, w):
        if not check_window(r, w): return False
        if extra and not extra(r, w): return False
        return True
    return dict(P=3, W=4, allow=[[(0,),(1,),(2,)]]*3, check=chk, init=tuple((x,) for x in init))
TARGET = [1, 0, 1, 1, 2, 2, 3, 3, 5, 5, 7, 8, 11, 12, 16, 18, 23, 26, 33, 37, 46, 52, 63, 72, 87, 98, 117, 133, 157, 178, 209, 236, 276, 312, 361, 408, 471, 530, 609, 686, 784, 881, 1004, 1126, 1279, 1433, 1621, 1814, 2048, 2286, 2574]
if __name__ == '__main__':
    from partutil import prod
    N = 50
    # (1) no part 1: implement as allow f_1 = 0 via an extra check on the window ending at size 1 (start index -2)
    def no1(r, w): return True
    R = make()
    # simplest: compute full GF then remove partitions containing 1 by computing with a fictitious huge forbid:
    # do it properly: extra rule: window ending at size 1 is the one starting at index -2 (r = (-2)%3 = 1); f_1 = w[3]
    import itertools
    def make_no1():
        R = make()
        base = R['check']
        def chk(r, w, _c=[0]):
            return base(r, w)
        return R
    # Use engine with explicit allowed list depending on size: emulate 'no part 1' by fictitious init that forbids it?
    # Instead count directly with a custom DP via engine3 by shifting: we test all fictitious inits and report matches.
    from engine3 import gf as g3
    p = prod({r:1 for r in (2,3,4,5,11,12,13,14)}, 16, N)
    print('target matches published series:', p[:51] == TARGET)
