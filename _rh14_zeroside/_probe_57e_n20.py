# -*- coding: utf-8 -*-
"""57e: push to N=20.  M=1024, NJ=40, dps=300."""
import os
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 300
CACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p_high.json'
R = mp.mpf(12)
M = 1024
NJ = 40

if os.path.exists(CACHE):
    p = [mp.mpf(s) for s in json.load(open(CACHE))]
    print('loaded %d moments' % len(p))
else:
    def Xi(t):
        s = mp.mpf('0.5') + mp.mpc(0, 1) * t
        return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)

    re, im = [], []
    print('sampling M=%d ...' % M, flush=True)
    for k in range(M):
        th = 2 * mp.pi * k / M
        t = R * mp.exp(mp.mpc(0, 1) * th)
        lg = mp.log(Xi(t))
        re.append(mp.re(lg))
        im.append(mp.im(lg))
        if k % 256 == 0:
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
        if j % 10 == 0:
            print('  moment', j, flush=True)
    json.dump([mp.nstr(x, 280) for x in p], open(CACHE, 'w'))
    print('cached %d moments' % len(p))

Y1 = mp.mpf(1) / mp.mpf('14.134725141734693790457251983562470270784257115699243175685567460') ** 2
print('Y1 =', mp.nstr(Y1, 25))

gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:8], dtype=float)

rows = []
for N in range(12, 21):
    m = [p[j] / (p[0] * Y1 ** j) for j in range(2 * N)]
    m = [mp.re(x) for x in m]

    Ps = []
    for n in range(N):
        if n == 0:
            Ps.append([mp.mpf(1)])
            continue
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

    bad = False
    b = [mp.mpf(0)]
    for n in range(1, N):
        r = norm2[n] / norm2[n - 1]
        if r <= 0:
            bad = True
            break
        b.append(mp.sqrt(r))

    print('\n--- N=%d ---' % N, end='')
    if bad:
        print('  norm2 negative at n=%d, skip' % n)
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
    errs = []
    for k in range(min(N, 8)):
        rel = abs(gam[k] - gtrue[k]) / gtrue[k]
        errs.append(rel)
        print('   x%d: %.14e  true %.14e  rel %.2e' % (k + 1, gam[k], gtrue[k], rel))
    rows.append((N, errs))

print('\n\n===== summary : rel error =====')
print('  N     x1        x2        x3        x4        x5        x6')
for N, errs in rows:
    s = '  %2d ' % N
    for k in range(6):
        s += ('  %.1e' % errs[k]) if k < len(errs) else '        -'
    print(s)