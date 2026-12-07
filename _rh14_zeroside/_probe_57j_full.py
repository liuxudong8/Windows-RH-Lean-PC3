# -*- coding: utf-8 -*-
"""57j: full-node diagnosis. compare ALL nodes x1..x_N against 40 known zeros."""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 420
p = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_57_p_n40.json'))]
Y1 = mp.mpf(1) / mp.mpf('14.1347251417346937904572519835624702707842571156992431756855674601499634298092567649490103931715760') ** 2
gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:40], dtype=float)
print('true zeros: %d, last = %.6f' % (len(gtrue), gtrue[-1]))

NMAX = 40
m = [mp.re(p[j] / (p[0] * Y1 ** j)) for j in range(2 * NMAX)]

Ps = [[mp.mpf(1)]]
for n in range(1, NMAX):
    A = mp.matrix(n, n)
    rhs = mp.matrix(n, 1)
    for k in range(n):
        for j2 in range(n):
            A[k, j2] = m[j2 + k]
        rhs[k] = -m[n + k]
    c = mp.lu_solve(A, rhs)
    Ps.append([c[j2] for j2 in range(n)] + [mp.mpf(1)])

norm2 = []
for n in range(NMAX):
    c = Ps[n]
    s = mp.mpf(0)
    for i in range(n + 1):
        for j2 in range(n + 1):
            s += c[i] * c[j2] * m[i + j2]
    norm2.append(s)

b = [mp.mpf(0)] + [mp.sqrt(norm2[n] / norm2[n - 1]) for n in range(1, NMAX)]

print('\n=== per-N  all-node error profile ===')
print('  N   last<=1e-12  last<=1e-9  last<=1e-6   err(x14)   err(x20)   err(x30)   err(x40)')
store = {}
for N in range(20, NMAX + 1):
    a = []
    for n in range(N):
        c = Ps[n]
        s = mp.mpf(0)
        for i in range(n + 1):
            for j2 in range(n + 1):
                s += c[i] * c[j2] * m[i + j2 + 1]
        a.append(s / norm2[n])
    Jm = np.zeros((N, N))
    for i in range(N):
        Jm[i, i] = float(a[i])
    for i in range(N - 1):
        Jm[i, i + 1] = Jm[i + 1, i] = float(b[i + 1])
    w, _ = np.linalg.eigh(Jm)
    u = np.sort(w)[::-1]
    y = u * float(Y1)
    gam = np.where(y > 0, 1.0 / np.sqrt(np.abs(y)), np.nan)

    err = np.full(N, np.nan)
    for k in range(N):
        if k < len(gtrue):
            err[k] = abs(gam[k] - gtrue[k]) / gtrue[k]
    store[N] = (gam.copy(), err.copy())

    def last(th):
        good = -1
        for k in range(min(N, len(gtrue))):
            if err[k] <= th:
                good = k
            else:
                break
        return good + 1
    l12, l9, l6 = last(1e-12), last(1e-9), last(1e-6)
    def e(k):
        return err[k] if k < N and not np.isnan(err[k]) else np.nan
    print('  %2d      %2d          %2d          %2d       %8.1e   %8.1e   %8.1e   %8.1e'
          % (N, l12, l9, l6, e(13), e(19), e(29), e(39)))

print('\n=== full profile at N=30 and N=40 ===')
for N in (30, 40):
    gam, err = store[N]
    print('\n--- N=%d ---' % N)
    for k in range(0, N, 1):
        if k >= len(gtrue):
            break
        flag = '' if err[k] <= 1e-9 else '   <<<'
        print('   x%2d  calc %.10f  true %.10f  rel %8.1e%s' % (k + 1, gam[k], gtrue[k], err[k], flag))

json.dump({str(N): [store[N][0].tolist(), store[N][1].tolist()] for N in store},
          open(r'C:\proj2\_rh14_zeroside\_probe_57j_nodes.json', 'w'))