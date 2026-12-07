# -*- coding: utf-8 -*-
"""57d: cache moments, scan N, find where Hankel inverse dies."""
import os
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 120
CACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p.json'

if os.path.exists(CACHE):
    p = [mp.mpf(s) for s in json.load(open(CACHE))]
    print('loaded %d moments from cache' % len(p))
else:
    R = mp.mpf(12)
    M = 512
    NJ = 24

    def Xi(t):
        s = mp.mpf('0.5') + mp.mpc(0, 1) * t
        return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)

    re, im = [], []
    print('sampling contour ...', flush=True)
    for k in range(M):
        th = 2 * mp.pi * k / M
        t = R * mp.exp(mp.mpc(0, 1) * th)
        lg = mp.log(Xi(t))
        re.append(mp.re(lg))
        im.append(mp.im(lg))
        if k % 128 == 0:
            print('  ', k, flush=True)
    imu = [im[0]]
    for k in range(1, M):
        d = im[k] - im[k - 1]
        while d > mp.pi:
            d -= 2 * mp.pi
        while d < -mp.pi:
            d += 2 * mp.pi
        imu.append(imu[-1] + d)
    logv = [mp.mpc(a, b) for a, b in zip(re, imu)]
    om = [mp.exp(mp.mpc(0, -2) * mp.pi * k / M) for k in range(M)]
    p = []
    print('DFT ...', flush=True)
    for j in range(1, NJ + 1):
        n = 2 * j
        S = mp.mpc(0)
        for k in range(M):
            S += logv[k] * (om[k] ** n)
        p.append(mp.re(-j * (S / M) / R ** (2 * j)))
    json.dump([mp.nstr(x, 110) for x in p], open(CACHE, 'w'))
    print('cached', len(p), 'moments, p_1 =', mp.nstr(p[0], 18))

Y1 = mp.mpf('5.005244123618687e-3')
gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:13], dtype=float)
ytrue = 1.0 / gtrue ** 2

for N in range(3, 13):
    m = [p[j] / (p[0] * Y1 ** j) for j in range(2 * N)]

    Ps = []
    for n in range(N):
        if n == 0:
            Ps.append([mp.mpf(1)])
            continue
        # c_n = 1 ;  sum_{j<n} c_j m_{j+k} = -m_{n+k},  k = 0..n-1
        A = mp.matrix(n, n)
        rhs = mp.matrix(n, 1)
        for k in range(n):
            for j2 in range(n):
                A[k, j2] = m[j2 + k]
            rhs[k] = -m[n + k]
        c = mp.lu_solve(A, rhs)
        Ps.append([c[j2] for j2 in range(n)] + [mp.mpf(1)])

    norm2 = []
    for n in range(N):
        c = Ps[n]
        s = mp.mpf(0)
        for i in range(n + 1):
            for j2 in range(n + 1):
                s += c[i] * c[j2] * m[i + j2]
        norm2.append(s)

    a = []
    for n in range(N):
        c = Ps[n]
        s = mp.mpf(0)
        for i in range(n + 1):
            for j2 in range(n + 1):
                s += c[i] * c[j2] * m[i + j2 + 1]
        a.append(s / norm2[n])

    b = [mp.mpf(0)]
    ok = True
    for n in range(1, N):
        r = norm2[n] / norm2[n - 1]
        if r <= 0:
            ok = False
            break
        b.append(mp.sqrt(r))

    print('\n--- N=%d ---' % N, end='')
    if not ok:
        print('  norm2 went negative, stop')
        continue

    Jm = np.zeros((N, N))
    for i in range(N):
        Jm[i, i] = float(a[i])
    for i in range(N - 1):
        Jm[i, i + 1] = Jm[i + 1, i] = float(b[i + 1])
    w, _ = np.linalg.eigh(Jm)
    u = np.sort(w)[::-1]
    y = u * float(Y1)
    gam = np.where(y > 0, 1.0 / np.sqrt(np.abs(y)), np.nan)
    print()
    for k in range(min(N, 5)):
        rel = abs(gam[k] - gtrue[k]) / gtrue[k]
        print('   x%d: %.10e  true %.10e  rel %.2e' % (k + 1, gam[k], gtrue[k], rel))