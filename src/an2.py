import json, sys, collections, glob
hits=[json.loads(l) for f in sys.argv[1:] for f2 in glob.glob(f) for l in open(f2)]
by=collections.defaultdict(list)
for h in hits: by[(h['T'], json.dumps(sorted(h['prod'].items(), key=lambda t:int(t[0]))))].append(h)
for k,L in sorted(by.items()):
    print(k[0], k[1], len(L), 'series:',len(set(h['h'] for h in L)))
    for h in L[:3]: print('    ', h['spec'])
