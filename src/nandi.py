"""Nandi's partitions (Takigiku-Tsuchioka arXiv:1910.12461, Conj. 1.2), with optional x-statistic.
lambda_1>=lambda_2>=...; gaps g_i = lambda_i - lambda_{i+1}.
N1: g_i != 1.  N2: lambda_i - lambda_{i+2} >= 3.  N3: lambda_i-lambda_{i+2}=3 => lambda_i != lambda_{i+1}.
N4: lambda_i-lambda_{i+2}=3 and lambda_i odd => lambda_{i+1} != lambda_{i+2}.
N5: lambda_i-lambda_{i+2}=4 and lambda_i odd => lambda_i!=lambda_{i+1} and lambda_{i+1}!=lambda_{i+2}.
N6: gap sequence does not contain contiguous block (3, 2*, 3, 0).
Sets: N1: no part 1. N2: m_i<=1 for i=1,2,3. N3: m1=m3=0, m2<=1, and lambda does not match (2k+3,2k,...,4,2) k>=1 (as a
contiguous block? Def 1.1 'match' = contiguous block; we implement as the smallest parts being 2,4,..,2k followed by 2k+3).
We add parts in INCREASING order; state = (last part value v, last gap gl (capped 6), N6-automaton, N3-initial-run flag)."""
import numpy as np
PR = 2147483647
CAP = 6
def ok_triple(x, v, g, gl):
    # new part x (largest so far) = lambda_i ; v = lambda_{i+1}; lambda_{i+2} = v - gl ; g = x - v
    if g == 1: return False                      # N1 (also checked for pairs)
    if gl >= CAP: return True                     # fewer than 2 previous parts or big gap: triple conditions vacuous
    t = g + gl
    if t < 3: return False                        # N2
    if t == 3:
        if g == 0: return False                   # N3
        if x % 2 == 1 and gl == 0: return False   # N4
    if t == 4 and x % 2 == 1 and (g == 0 or gl == 0): return False   # N5
    return True
def auto_step(a, g):
    # reversed pattern read from smallest part upward: 0, 3, 2*, 3   states: 0 start, 1 seen 0, 2 seen 0 3 (2*)
    if a == 2:
        if g == 2: return 2
        if g == 3: return -1
    if a == 1 and g == 3: return 2
    if g == 0: return 1
    return 0
def gf_nandi(which, N, D=0, xstat=None):
    """returns array [N+1][D+1] mod PR"""
    from collections import defaultdict
    # state: (v, gl, a, r) ; r = N3 initial-run state: 0 = run active expecting next 2-step (or 3 -> reject), 1 = free
    cur = defaultdict(lambda: np.zeros((N+1, D+1), dtype=np.int64))
    start = np.zeros((N+1, D+1), dtype=np.int64); start[0, 0] = 1
    total = start.copy()
    # first part x
    for x in range(1, N+1):
        if which == 1 and x == 1: continue
        if which == 3 and x in (1, 3): continue
        dx = xstat(x) if xstat else 0
        if dx > D: continue
        r = 0 if (which == 3 and x == 2) else 1
        cur[(x, CAP, 0, r)][x, dx] += 1
    # process states in increasing order of v (parts added increasing)
    for v in range(1, N+1):
        while True:
          keys = [k for k in list(cur.keys()) if k[0] == v]
          if not keys: break
          for key in keys:
              poly = cur.pop(key) % PR
              total = (total + poly) % PR
              _, gl, a, r = key
              for x in range(v, N+1):
                  g = x - v
                  if not ok_triple(x, v, g, gl): continue
                  a2 = auto_step(a, min(g, CAP))
                  if a2 < 0: continue
                  # multiplicity restrictions for N2 / N3 small parts
                  if which == 2 and g == 0 and x <= 3: continue
                  if which == 3 and g == 0 and x <= 3: continue
                  if which == 3 and x in (1, 3): continue
                  r2 = r
                  if r == 0:
                      if g == 2: r2 = 0
                      elif g == 3: continue          # matches (2k+3, 2k, ..., 4, 2)
                      else: r2 = 1
                  dx = xstat(x) if xstat else 0
                  if dx > D: continue
                  # weight shift by x
                  if x > N: break
                  tgt = cur[(x, min(g, CAP), a2, r2)]
                  tgt[x:, dx:] += poly[:N+1-x, :D+1-dx]
    return total % PR
if __name__ == '__main__':
    from engine import exponents
    from census8 import period_mod_p
    N = 120
    for w in (1, 2, 3):
        s = gf_nandi(w, N)[:, 0]
        b = exponents([int(x) for x in s]); T = period_mod_p(b)
        print('N%d' % w, T, sorted({n % T: b[n] for n in range(1, T+1) if b[n]}.items()) if T else list(s[:20]))
