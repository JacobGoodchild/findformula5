"""RIGOROUS census of the distinct-part residue-gap rule space S(P,W):
  distinct parts; for each residue r mod P a set D_r of forbidden differences in {1..W-1}
  (parts i and i+d not both present when i%P==r); initial condition = set of fictitious parts in {2-W,...,0}.
For each rule: series to q^N modulo prime p; exponents b_n (F = prod (1-q^n)^{-b_n}) mod p.
A rule is a PRODUCT CANDIDATE iff exists T<=TMAX with b_n == b_{n+T} (mod p) for all n<=N-T.
Otherwise we record a certificate: for every T<=TMAX a witness n with b_n != b_{n+T} (mod p) -- this proves
(rigorously, since unequal mod p implies unequal) that F is not a product with period <= TMAX.
Also records whether the residue-dependency graph is connected (else the GF trivially factorises)."""
import json, sys, os, itertools, hashlib
from multiprocessing import Pool
from engine3 import gf, PR
from engine import exponents
from sweep8 import make, rules
N = 150; TMAX = 50
def period_mod_p(b):
    M = len(b) - 1
    for T in range(1, TMAX+1):
        if all(b[n] == b[n+T] for n in range(1, M-T+1)): return T
    return None
def connected(P, D):
    adj = {r: set() for r in range(P)}
    for r in range(P):
        for d in D[r]:
            adj[r].add((r+d) % P); adj[(r+d) % P].add(r)
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == P
def work(spec):
    P, W, D, init = spec
    s = gf(make(P, W, D, init), N)
    if s[0] != 1: return ('empty', spec, None)
    b = exponents(s)
    T = period_mod_p(b)
    if T is None: return ('cert', spec, None)
    h = hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12]
    prod = {n % T: b[n] for n in range(1, T+1) if b[n]}
    return ('hit', spec, dict(T=T, prod=prod, h=h, connected=connected(P, D)))
if __name__ == '__main__':
    P, W = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/census8_P{P}_W{W}.jsonl'
    rs = list(rules(P, W)); print('rules', len(rs), flush=True)
    done = int(open(out + '.progress').read()) if os.path.exists(out + '.progress') else 0
    stats = json.load(open(out + '.stats')) if os.path.exists(out + '.stats') else {'cert': 0, 'hit': 0, 'empty': 0}
    CH = 8000
    with Pool(int(os.environ.get('NPROC', 4))) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=50)
            with open(out, 'a') as f:
                for kind, spec, info in res:
                    stats[kind] += 1
                    if kind == 'hit': f.write(json.dumps(dict(spec=spec, **info)) + '\n')
            json.dump(stats, open(out + '.stats', 'w'))
            open(out + '.progress', 'w').write(str(st + CH))
            print('done', min(st + CH, len(rs)), stats, flush=True)
