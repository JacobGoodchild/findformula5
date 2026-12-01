"""Classify product hits as 'distinct parts with residues in S mod L' (Schur-type)."""
import json, sys, glob, itertools, collections
def dp_expo(S, L, T):
    # exponents b_n for prod_{n mod L in S}(1+q^n) = prod (1-q^{2n})/(1-q^n), as function of n mod T (T multiple of 2L)
    e = {}
    for n in range(1, T+1):
        v = (1 if n % L in S else 0) - (1 if n % 2 == 0 and (n//2) % L in S else 0)
        e[n % T] = v
    return {k: v for k, v in e.items() if v}
def classify(T, prod):
    prod = {int(k) % T: v for k, v in prod.items()}
    for L in range(1, T+1):
        if T % L or (2*L) % T and T % (2*L): continue
        TT = max(T, 2*L)
        if TT % T: continue
        target = {r: prod.get(r % T, 0) for r in range(TT)}
        target = {k: v for k, v in target.items() if v}
        # S determined: residue r in S iff exponent at odd... brute force
        if L > 12: continue
        for k in range(L+1):
            for S in itertools.combinations(range(L), k):
                if dp_expo(set(S), L, TT) == target: return (L, S)
    return None
if __name__ == '__main__':
    rows = [json.loads(l) for f in sys.argv[1:] for g in glob.glob(f) for l in open(g)]
    seen = collections.defaultdict(list)
    for r in rows:
        c = classify(r['T'], r['prod'])
        if c: seen[c].append(r['spec'])
    for c, specs in sorted(seen.items()):
        L, S = c
        print(f'distinct parts, residues mod {L} in {S} (avoid {sorted(set(range(L))-set(S))}):  {len(specs)} rules; e.g. {specs[0]}')
