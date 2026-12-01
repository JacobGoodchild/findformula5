import itertools, json
from multiprocessing import Pool
import mptype
from mptype import make, job, TG, PATS
def rules():
    opts = [()] + [(p,) for p in PATS]
    inits = [(0,0,0),(0,0,1),(0,1,0),(0,0,2),(1,0,0),(0,1,1),(0,2,0),(1,1,0)]
    for S in itertools.product(opts, repeat=6):
        if all(len(s) == 0 for s in S): continue
        for init in inits: yield (6, 2, S, init)
if __name__ == '__main__':
    rs = list(rules()); print('rules', len(rs), flush=True)
    seen = {}
    with Pool(4) as p, open('../data/mptype6.jsonl', 'w') as f:
        for k, r in enumerate(p.imap_unordered(job, rs, chunksize=64)):
            if r:
                f.write(json.dumps(r) + '\n')
                key = (r['T'], tuple(sorted(r['prod'].items())))
                if key not in seen:
                    seen[key] = r['spec']; flag = ''
                    if all(v == 1 for v in r['prod'].values()):
                        for (M, al), name in TG.items():
                            if M % r['T'] == 0 and {x for x in range(M) if r['prod'].get(x % r['T'], 0) == 1} == set(al): flag = '  <<< ' + name
                    print('PRODUCT', r['T'], sorted(r['prod'].items()), r['spec'], flag, flush=True)
            if k % 100000 == 0: print('progress', k, flush=True)
    print('finished', flush=True)
