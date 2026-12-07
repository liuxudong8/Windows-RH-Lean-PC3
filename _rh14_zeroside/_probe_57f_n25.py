# -*- coding: utf-8 -*-
"""57f: N=25 extension.  M=2048, NJ=50, chunked sampling (resumable)."""
import os
import json
import mpmath as mp
import numpy as np

DPS = 150
CHUNK = 256
M = 2048
NJ = 50
R = mp.mpf(12)
CDIR = r'C:\proj2\_rh14_zeroside\_57f_chunks'
PCACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p_n25.json'
os.makedirs(CDIR, exist_ok=True)

mp.mp.dps = DPS


def Xi(t):
    s = mp.mpf('0.5') + mp.mpc(0, 1) * t
    return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


# ---------- 1. sampling, chunked ----------
print('sampling M=%d, chunk=%d' % (M, CHUNK), flush=True)
for c0 in range(0, M, CHUNK):
    f = os.path.join(CDIR, 'c_%05d.json' % c0)
    if os.path.exists(f):
        print('  chunk %5d cached' % c0, flush=True)
        continue
    vals = []
    for k in range(c0, min(c0 + CHUNK, M)):
        th = 2 * mp.pi * k / M
        t = R * mp.exp(mp.mpc(0, 1) * th)
        lg = mp.log(Xi(t))
        vals.append([mp.nstr(mp.re(lg), 80), mp.nstr(mp.im(lg), 80)])
    json.dump(vals, open(f, 'w'))
    print('  chunk %5d done' % c0, flush=True)

# ---------- 2. merge + unwrap + DFT ----------
if os.path.exists(PCACHE):
    p = [mp.mpf(s) for s in json.load(open(PCACHE))]
    print('loaded %d moments' % len(p))
else:
    re, im = [], []
    for c0 in range(0, M, CHUNK):
        vals = json.load(open(os.path.join(CDIR, 'c_%05d.json' % c0)))
        for a, b in vals:
            re.append(mp.mpf(a))
            im.append(mp.mpf(b))
    imu = [im[0]]
    for k in range(1, M):
        d = im[k] - im[k - 1]
        while d > mp.pi:
            d -= 2 * mp.pi
        while d < -mp.pi:
            d += 2 * mp.pi
        imu.append(imu[-1] + d)
    print('winding =', mp.nstr(imu[-1] - imu[0], 10))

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
    json.dump([mp.nstr(x, 120) for x in p], open(PCACHE, 'w'))
    print('cached %d moments' % len(p))

# ---------- 3. N scan ----------
mp.mp.dps = 500
Y1 = mp.mpf(1) / mp.mpf('14.134725141734693790457251983562470270784257115699243175685567460') ** 2
gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:12], dtype=float)

rows = []
for N in range(20, 26):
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
            print('\n--- N=%d ---  norm2 negative at n=%d' % (N, n))
            break
        b.append(mp.sqrt(r))
    if bad:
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

    print('\n--- N=%d ---' % N)
    errs = []
    for k in range(min(N, 10)):
        if k < len(gtrue):
            rel = abs(gam[k] - gtrue[k]) / gtrue[k]
        else:
            rel = np.nan
        errs.append(rel)
        print('   x%d: %.14e  true %.14e  rel %.2e'
              % (k + 1, gam[k], gtrue[k] if k < len(gtrue) else np.nan, rel))
    rows.append((N, errs))

print('\n\n===== summary : rel error (N=20..25) =====')
print('  N      x6        x7        x8        x9        x10')
for N, errs in rows:
    s = '  %2d ' % N
    for k in range(5, 10):
        s += ('  %.1e' % errs[k]) if k < len(errs) and not np.isnan(errs[k]) else '        -'
    print(s)