import json, sys, collections
from engine import gf_rule, exponents, find_period
from sweep1 import norm, N
files = sys.argv[1:]
hits = [json.loads(l) for f in files for l in open(f)]
# trivial: GF equals same rule with all windows removed
def strip(R):
    R2 = dict(R); R2['win'] = [[[1]*R['W'], None] for _ in R['win']]; return R2
import hashlib
def H(R):
    s = gf_rule(norm(R), N); return hashlib.md5(str(list(s[:N+1])).encode()).hexdigest()[:12]
by = collections.defaultdict(list)
for h in hits: by[h['h']].append(h)
print('distinct series', len(by))
nontriv = {}
for k, L in by.items():
    ser = gf_rule(norm(L[0]['rule']), N)
    from math import gcd
    g=0
    for i,x in enumerate(ser):
        if x and i: g=gcd(g,i)
    if g>1: continue
    if any(H(strip(h['rule'])) == k for h in L[:3]):
        continue
    nontriv[k] = L
print('nontrivial distinct', len(nontriv))
byprod = collections.defaultdict(list)
for k, L in nontriv.items():
    p = L[0]; byprod[(p['T'], json.dumps(sorted(p['prod'].items())))].append(L)
for (T, pr), LL in sorted(byprod.items()):
    L = LL[0]
    print(f'T={T} prod={pr}  #series={len(LL)} #rules={sum(len(x) for x in LL)}  ex={L[0]["rule"]}')
