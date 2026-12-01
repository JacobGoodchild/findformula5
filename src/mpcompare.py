"""Compare my level-L rule R_L (levelL.ok, with caps) with Meurman-Primc (11.2.6) (s0,s1)=(2,1) ideal, as SETS."""
from collections import Counter
from levelL import ok
from brute import parts
def in_RL(l, L, caps):
    f = Counter(l); mx = max(l) if l else 0
    for k, c in caps.items():
        if f[k] > c: return False
    if any(v > L for v in f.values()): return False
    for k in range(1, mx + 4):
        if not ok(L, k, f[k-3], f[k-2], f[k-1], f[k]): return False
    return True
def in_MP21(l, k, k0, k1):
    f = Counter(l); mx = max(l) if l else 0
    if f[2] > k0 or f[1] > k1: return False
    for j in range(0, mx//3 + 3):
        g = lambda r: f[r] if r >= 1 else 0
        if g(3*j+1) + g(3*j) + g(3*j-2) > k: return False
        if g(3*j) + g(3*j-1) + g(3*j-2) > k: return False
        if g(3*j+2) + g(3*j+1) + g(3*j) > k: return False
        if g(3*j+2) + g(3*j) + g(3*j-1) > k: return False
    return True
def in_MP12(l, k, k0, k1):
    f = Counter(l); mx = max(l) if l else 0
    if f[1] > k0 or f[2] > k1: return False
    g = lambda r: f[r] if r >= 1 else 0
    for j in range(0, mx//3 + 3):
        if g(3*j+2) + g(3*j) + g(3*j-1) > k: return False
        if g(3*j) + g(3*j-1) + g(3*j-2) > k: return False
        if g(3*j+2) + g(3*j+1) + g(3*j) > k: return False
        if g(3*j+1) + g(3*j) + g(3*j-2) > k: return False
    return True
NB = 22
for L, caps, label in [(2, {1: 0}, 'L=2 no part 1'), (2, {2: 0}, 'L=2 no part 2'), (2, {1: 1, 2: 1}, 'L=2 1,2 once'),
                       (3, {1: 2, 2: 1}, 'L=3 caps(2,1)'), (1, {1: 0, 2: 1}, 'L=1 Capparelli')]:
    mine = [frozenset() for _ in range(NB+1)]
    S = {n: set(l for l in parts(n) if in_RL(l, L, caps)) for n in range(NB+1)}
    best = []
    for name, fn in [('MP(2,1)', in_MP21), ('MP(1,2)', in_MP12)]:
        for k0 in range(L+1):
            k1 = L - k0
            T = {n: set(l for l in parts(n) if fn(l, L, k0, k1)) for n in range(NB+1)}
            same_count = all(len(S[n]) == len(T[n]) for n in range(NB+1))
            same_set = all(S[n] == T[n] for n in range(NB+1))
            if same_count: best.append((name, (k0, k1), 'SAME SET' if same_set else 'same counts, DIFFERENT sets'))
    print(label, '->', best)
