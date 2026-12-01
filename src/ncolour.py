"""n-colour partitions (Agarwal-Andrews 'n copies of n'): part m comes in colours m_1..m_m.
RULE: allowed(m,i) predicate; consecutive parts n_j < m_i (sizes increasing) must satisfy
weighted difference wd = (m-n) - (i+j) >= c   (c >= 0, so sizes strictly increase);
smallest part m_i must satisfy m - i >= s  (i.e. wd against a fictitious part 0_0 is >= s).
GF computed mod PR to q^N by DP over key k = n+j of the previous part with prefix sums."""
import numpy as np
PR = 2147483647
def gf_ncol(allowed, c, s, N, exact=False):
    dt = object if exact else np.int64
    K = 2*N + 2
    H = np.zeros((K+1, N+1), dtype=dt)     # H[k][w] = sum over partitions whose last part has key <= k ... built as prefix
    G = np.zeros((K+1, N+1), dtype=dt)     # G[k][w] = sum over partitions whose last part has key exactly k
    tot = np.zeros(N+1, dtype=dt); tot[0] = 1
    for m in range(1, N+1):
        newG = []
        for i in range(1, m+1):
            if not allowed(m, i): continue
            row = np.zeros(N+1, dtype=dt)
            if m - i >= s: row[m] += 1                      # m_i as smallest part
            lim = m - i - c                                  # predecessors with key <= lim
            if lim >= 2:
                lim = min(lim, K)
                row[m:] += H[lim][:N+1-m]
            if not exact: row %= PR
            newG.append((m + i, row))
        for k, row in newG:
            G[k] += row; tot += row
        if not exact:
            G %= PR; tot %= PR
        # rebuild prefix H for keys (only keys up to 2m change); cheap enough
        H = np.cumsum(G, axis=0)
        if not exact: H %= PR
    return tot % PR if not exact else tot
if __name__ == '__main__':
    import sys
    from engine import exponents, find_period, describe_product
    # quick sanity: allowed only i=1 (ordinary distinct parts), c=1 -> (m-n) >= 3?? wd=(m-n)-2>=c
    for c in (0, 1):
        s = gf_ncol(lambda m, i: i == 1, c, 0, 60)
        b = exponents(s); T = find_period(b); print('i=1 only, c=%d' % c, T, describe_product(b, T) if T else list(s[:15]))
