"""Sweep 4: overpartition analogues of distance-2 periodic rules.
Size i carries v=(p,o): p plain copies, o in {0,1} overlined copy. t=p+o.
Base: t_i+t_{i+1}+t_{i+2} <= K3 (W=3). Per residue r (mod P): adjacency ban subset of kinds {PP,PO,OP,OO}
(kind of v_i, kind of v_{i+1}); also 'DP' option: if 'D' in bans, ban p_i>=2 at that residue.
Uniform caps: pcap (max plain copies), ocap (0/1)."""
import json, sys, os, itertools, hashlib
from math import gcd
from multiprocessing import Pool
from engine3 import gf
from engine import exponents, find_period, describe_product
N = 120
KINDS = ['PP','PO','OP','OO']
def make(K3, P, pcap, ocap, bans, init):
    allow = [[(p,o) for p in range(pcap+1) for o in range(ocap+1)] for r in range(P)]
    banset = [set(b) for b in bans]
    def chk(r, w):
        if sum(a+b for a,b in w) > K3: return False
        (p0,o0),(p1,o1) = w[0], w[1]
        B = banset[r]
        if B:
            if p0 and p1 and 'PP' in B: return False
            if p0 and o1 and 'PO' in B: return False
            if o0 and p1 and 'OP' in B: return False
            if o0 and o1 and 'OO' in B: return False
            if 'D' in B and p0 >= 2: return False
        return True
    return dict(P=P, W=3, allow=allow, check=chk, init=tuple(tuple(x) for x in init))

def rules(K3, P):
    out = []
    for pcap in [1,2]:
        for ocap in [1]:
            opts = []
            for k in range(0, 5):
                for c in itertools.combinations(KINDS, k):
                    opts.append(c)
            if pcap == 2: opts = opts + [c + ('D',) for c in opts]
            for bans in itertools.product(opts, repeat=P):
                inits = [((0,0),(0,0)), ((0,0),(1,0)), ((0,0),(0,1)), ((0,0),(1,1)), ((1,0),(0,0)), ((0,0),(2,0))]
                for init in inits:
                    if sum(map(sum, init)) > K3: continue
                    if init[1][0] > pcap: continue
                    out.append((K3, P, pcap, ocap, bans, init))
    return out

def work(spec):
    s = gf(make(*spec), N)
    g = 0
    for i, x in enumerate(s):
        if x and i: g = gcd(g, i)
    if g != 1: return None
    b = exponents(s)
    T = find_period(b, maxper=N//3)
    if T is None: return None
    return dict(spec=spec, T=T, prod=describe_product(b, T), h=hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12])

if __name__ == '__main__':
    K3, P = int(sys.argv[1]), int(sys.argv[2])
    out = f'../data/sweep4_K{K3}_P{P}.jsonl'
    rs = rules(K3, P); print('rules', len(rs), flush=True)
    done = int(open(out + '.progress').read()) if os.path.exists(out + '.progress') else 0
    CH = 4000
    with Pool(4) as pool:
        for st in range(done, len(rs), CH):
            res = pool.map(work, rs[st:st+CH], chunksize=25)
            with open(out, 'a') as f:
                for r in res:
                    if r: f.write(json.dumps(r) + '\n')
            open(out + '.progress', 'w').write(str(st + CH))
            print('done', st + CH, flush=True)
