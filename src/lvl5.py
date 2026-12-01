"""Target-driven search for A2(2) level-5 (mod 16) / level-6 (mod 18) partition rules.
Rule: period 2 (parity of part), window W=4. Base: sum of f over any B consecutive sizes <= K (B,K) in {(4,3),(3,2),(5,4),(4,2)}.
Per parity r: cap c_r in {1,2}; upward-closed bans U1_r on (f_i,f_{i+1}), U2_r on (f_i,f_{i+2}); optional indicator ban d=3.
Init: fictitious (f_{-2},f_{-1},f_0)."""
import itertools, json, sys
from multiprocessing import Pool
from engine3 import gf
from engine import exponents
from census8 import period_mod_p
N = 160
A2 = [(), ((1,1),), ((1,2),), ((2,1),), ((1,2),(2,1)), ((2,2),)]
TARGETS = {16: [{2,3,4,5,11,12,13,14}, {1,4,6,7,9,10,12,15}], 18: [{2,3,4,5,6,12,13,14,15,16}, {1,3,4,6,8,10,12,14,15,17}, {2,3,6,7,8,10,11,12,15,16}]}
def make(B, K, caps, U1, U2, d3, init):
    def chk(r, w):
        f = [v[0] for v in w]
        if sum(f[:B]) > K: return False
        for a, b in U1[r]:
            if f[0] >= a and f[1] >= b: return False
        for a, b in U2[r]:
            if f[0] >= a and f[2] >= b: return False
        if d3[r] and f[0] and f[3]: return False
        return True
    return dict(P=2, W=4, allow=[[(x,) for x in range(caps[r]+1)] for r in range(2)], check=chk, init=tuple((x,) for x in init))
def rules():
    for B, K in [(4,3),(3,2),(5,4)]:
        Wb = max(B, 4)
        for caps in itertools.product((1,2), repeat=2):
            opts = [u for u in A2]
            for U1 in itertools.product(opts, repeat=2):
                if any(max(max(p) for p in u) > caps[r] for r, u in enumerate(U1) if u): continue
                for U2 in itertools.product(opts, repeat=2):
                    for d3 in itertools.product((0,1), repeat=2):
                        for init in [(0,0,0),(0,0,1),(0,1,0),(0,0,2),(1,0,0),(0,1,1)]:
                            yield (B, K, caps, U1, U2, d3, init)
def job(spec):
    B = spec[0]
    if B > 4: return None   # (5,4) needs W=5: skip in this version
    s = gf(make(*spec), N)
    if s[0] != 1 or all(int(x) == 0 for x in s[1:]): return None
    from math import gcd
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g > 1: return None
    b = exponents(s); T = period_mod_p(b)
    if not T: return None
    prod = {n % T: b[n] for n in range(1, T+1) if b[n]}
    return dict(spec=spec, T=T, prod=prod)
if __name__ == '__main__':
    rs = list(rules()); print('rules', len(rs), flush=True)
    seen = {}
    with Pool(4) as p, open('../data/lvl5.jsonl', 'w') as f:
        for k, r in enumerate(p.imap_unordered(job, rs, chunksize=32)):
            if r:
                f.write(json.dumps(r) + '\n')
                key = (r['T'], tuple(sorted(r['prod'].items())))
                if key not in seen:
                    seen[key] = r['spec']
                    flag = ''
                    if r['T'] in TARGETS and all(v == 1 for v in r['prod'].values()) and set(r['prod']) in TARGETS[r['T']]: flag = '  <<< LIE TARGET'
                    print('NEW PRODUCT', r['T'], sorted(r['prod'].items()), r['spec'], flag, flush=True)
            if k % 20000 == 0: print('progress', k, flush=True)
    print('finished', flush=True)
