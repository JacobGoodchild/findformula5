def parts(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for rest in parts(n-p,p): yield (p,)+rest
def kr1(l):
    for j in range(len(l)-2):
        if l[j]-l[j+2]<3: return False
    for j in range(len(l)-1):
        if l[j]-l[j+1]<=1 and (l[j]+l[j+1])%3!=0: return False
    return True
print([sum(1 for l in parts(n) if kr1(l)) for n in range(25)])
