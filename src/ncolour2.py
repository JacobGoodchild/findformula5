"""n-colour partitions with parity-dependent weighted-difference thresholds.
cth[(pp, pn)] = threshold c for consecutive parts n_j (parity pp) < m_i (parity pn): (m-n)-(i+j) >= c >= 0.
allowed(m,i); smallest part needs m - i >= s."""
import numpy as np
PR = 2147483647
def gf_ncol2(allowed, cth, s, N, exact=False):
    dt = object if exact else np.int64
    K = 2*N + 2
    G = [np.zeros((K+1, N+1), dtype=dt) for _ in range(2)]   # by parity of last part
    H = [np.cumsum(g, axis=0) for g in G]
    tot = np.zeros(N+1, dtype=dt); tot[0] = 1
    for m in range(1, N+1):
        pn = m % 2; new = []
        for i in range(1, m+1):
            if not allowed(m, i): continue
            row = np.zeros(N+1, dtype=dt)
            if m - i >= s: row[m] += 1
            for pp in (0, 1):
                lim = m - i - cth[(pp, pn)]
                if lim >= 2:
                    row[m:] += H[pp][min(lim, K)][:N+1-m]
            if not exact: row %= PR
            new.append((m + i, row))
        for k, row in new:
            G[pn][k] += row; tot += row
        if not exact:
            G[pn] %= PR; tot %= PR
        H[pn] = np.cumsum(G[pn], axis=0)
        if not exact: H[pn] %= PR
    return tot
