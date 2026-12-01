from partutil import distinct
DE = {0:(1,), 1:(2,3), 2:(1,2,3,4)}           # E1 rule
DC = {0:(1,2), 1:(1,2,3), 2:(1,3)}             # Capparelli rule (sweep8 form), plus part 1 forbidden
def ok(S, D): return all(not (m+d in S) for m in S for d in D[m % 3])
def phi(S): return frozenset(m - (1 if m % 3 == 2 else 2 if m % 3 == 1 else 0) for m in S)
allgood = True
for n in range(1, 41):
    E = set(frozenset(l) for l in distinct(n, n) if ok(set(l), DE))
    # Capparelli partitions of weight n' mapping to weight n: n' = n + (#≡2) + 2(#≡1); enumerate n' up to 3n
    img = set()
    for n2 in range(n, 3*n+1):
        for l in distinct(n2, n2):
            S = set(l)
            if 1 in S or not ok(S, DC): continue
            T = phi(S)
            if sum(T) == n: img.add(T)
    if img != E:
        allgood = False
        print('n', n, '|E|', len(E), '|phi(Cap)|', len(img), 'E-img', sorted(map(sorted, E - img))[:3], 'img-E', sorted(map(sorted, img - E))[:3])
        break
print('phi(Capparelli) == E1 for n<=40' if allgood else 'shift map is NOT a bijection onto E1')
