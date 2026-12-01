import json, glob, collections
import thetascan as t
from engine3 import gf
from engine import exponents
def eventually_periodic(b, n0max=30, Tmax=40):
    M = len(b) - 1
    for T in range(1, Tmax+1):
        for n0 in range(1, n0max+1):
            if all(b[n] == b[n+T] for n in range(n0, M-T+1)):
                return T, n0
    return None
rows = []
for f in sorted(glob.glob('../data/theta_*.jsonl')):
    rows += [json.loads(l) for l in open(f)]
by = collections.defaultdict(list)
for r in rows: by[r['h']].append(r)
print('candidate series:', len(by))
genuine = []
for h, L in by.items():
    r = L[0]
    s = gf(t.mk(r['kind'], r['spec']), t.N)
    b = exponents(s)
    ep = eventually_periodic(b)
    if ep: print('  poly x product   ', r['kind'], r['spec'], 'period', ep[0], 'from n0 =', ep[1])
    else:
        genuine.append(r); print('  GENUINE (not eventually periodic):', r['kind'], r['spec'], [(x[0], x[1]) for x in r['hits']])
json.dump(genuine, open('../data/theta_genuine.json', 'w'))
