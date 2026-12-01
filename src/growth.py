import numpy as np, math
def ceff(a, lo=None, hi=None):
    """fit log a(n) = A sqrt(n) + B log n + C on [lo,hi]; return c = 3A^2/(2 pi^2). a: exact ints or floats"""
    N = len(a) - 1
    lo = lo or N//2; hi = hi or N
    xs = [n for n in range(lo, hi+1) if a[n] > 0]
    X = np.array([[math.sqrt(n), math.log(n), 1.0] for n in xs]); y = np.array([math.log(float(a[n])) for n in xs])
    A = np.linalg.lstsq(X, y, rcond=None)[0][0]
    return 3*A*A/(2*math.pi**2)
if __name__ == '__main__':
    from partutil import prod
    for M, R, name in [(14, [2,3,4,10,11,12], 'Nandi N1 product'), (18, [2,3,4,5,6,12,13,14,15,16], 'level-6 target'), (12, [2,3,9,10], 'Capparelli')]:
        p = prod({r:1 for r in R}, M, 400)
        print(name, 'c_eff fit =', round(ceff(p, 200, 400), 4), ' exact =', round(len(R)/M, 4))
