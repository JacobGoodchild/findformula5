"""Record series fingerprints for ALL uniform rules (sweep5 space with c<=3), to find equinumerous pairs."""
import json, sys, os, hashlib
from multiprocessing import Pool
from engine3 import gf
from sweep5 import make, rules
N = 100
def work(spec):
    s = gf(make(*spec), N)
    if s[0] != 1: return None
    return (spec, hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:16], int(s[N]))
if __name__ == '__main__':
    allr = []
    for W, K in [(2,2),(2,3),(2,4),(3,2),(3,3),(3,4)]:
        allr += [r for r in rules(W, K) if r[2] <= 3]
    print('rules', len(allr), flush=True)
    with Pool(4) as pool:
        res = pool.map(work, allr, chunksize=50)
    with open('../data/collide_N100.jsonl', 'w') as f:
        for r in res:
            if r: f.write(json.dumps(r) + '\n')
    print('done', flush=True)
