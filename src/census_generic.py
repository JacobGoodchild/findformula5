"""Rigorous census (same certificate logic as census8.py) for other rule spaces.
Usage: python3 census_generic.py SPACE ARGS...
 SPACE=pattern  K3 P   : sweep3 space (window-3 sum<=K3, per-residue caps, upward-closed bans on (f_i,f_{i+1}), A2 bans)
 SPACE=uniform  W K    : sweep5 space restricted to caps c<=3 (uniform; bans at distance 1,2)
 SPACE=twocol          : sweep7 space (2 colours, caps<=2)"""
import json, sys, os, hashlib
from multiprocessing import Pool
from engine3 import gf
from engine import exponents
from census8 import period_mod_p, N
SPACE = sys.argv[1]; ARGS = [int(x) for x in sys.argv[2:]]
if SPACE == 'pattern':
    import sweep3, sweep3b
    def gen(): return list(sweep3.rules(*ARGS))
    mk = lambda spec: sweep3b.make(*spec)
    conn = lambda spec: True    # base window links all residues
elif SPACE == 'uniform':
    import sweep5
    def gen(): return [r for r in sweep5.rules(*ARGS) if r[2] <= 3]
    mk = lambda spec: sweep5.make(*spec)
    conn = lambda spec: True
elif SPACE == 'twocol':
    import sweep7
    def gen(): return sweep7.rules()
    mk = lambda spec: sweep7.make(*spec)
    def conn(spec):
        ca, cb, same, D1, D2, L, init = spec
        return bool(same) or any(k in ('AB','BA') for k in list(D1) + list(D2)) or L is not None
def work(spec):
    s = gf(mk(spec), N)
    if s[0] != 1: return ('empty', spec, None)
    b = exponents(s)
    T = period_mod_p(b)
    if T is None: return ('cert', spec, None)
    h = hashlib.md5(str([int(x) for x in s]).encode()).hexdigest()[:12]
    return ('hit', spec, dict(T=T, prod={n % T: b[n] for n in range(1, T+1) if b[n]}, h=h, connected=conn(spec)))
if __name__ == '__main__':
    tag = SPACE + '_' + '_'.join(map(str, ARGS))
    out = f'../data/census_{tag}.jsonl'
    rs = gen(); print(tag, 'rules', len(rs), flush=True)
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
