# -*- coding: utf-8 -*-
"""57g: N=30 probe. M=4096, NJ=60, dps=1000, chunked sampling (resumable).
   Question: does the second wall (Hankel conditioning) actually appear?"""
import os
import json
import mpmath as mp
import numpy as np

DPS_SAMPLE = 150
CHUNK = 256
M = 4096
NJ = 60
R = mp.mpf(12)
CDIR = r'C:\proj2\_rh14_zeroside\_57g_chunks'
PCACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p_n30.json'
os.makedirs(CDIR, exist_ok=True)

mp.mp.dps = DPS_SAMPLE


def Xi(t):
    s = mp.mpf('0.5') + mp.mpc(0, 1) * t
    return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


print('=== sampling M=%d (chunk=%d) ===' % (M, CHUNK), flush=True)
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
    print('  chunk %5d / %d done' % (c0, M), flush=True)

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
    print('=== DFT (NJ=%d) ===' % NJ, flush=True)
    for j in range(1, NJ + 1):
        n = 2 * j
        S = mp.mpc(0)
        for k in range(M):
            S += logv[k] * (om[k] ** n)
        p.append(mp.re(-j * (S / M) / R ** (2 * j)))
        if j % 10 == 0:
            print('  moment %d' % j, flush=True)
    json.dump([mp.nstr(x, 130) for x in p], open(PCACHE, 'w'))
    print('cached %d moments' % len(p))

# ---------- scan ----------
mp.mp.dps = 1000
Y1 = mp.mpf(1) / mp.mpf('14.1347251417346937904572519835624702707842571156992431756855674601499634298092567649490103931715610') ** 2
gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:15], dtype=float)

print('\n=== N scan 20..30 (dps=1000) ===', flush=True)
rows = []
for N in range(20, 31):
    m = [mp.re(p[j] / (p[0] * Y1 ** j)) for j in range(2 * N)]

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

    neg = [n for n in range(1, N) if norm2[n] <= 0]
    if neg:
        print('\n--- N=%d ---  *** norm2 NEGATIVE / ZERO at n=%s  -> WALL ***' % (N, neg[:5]), flush=True)
        rows.append((N, None, neg[0]))
        continue

    b = [mp.mpf(0)] + [mp.sqrt(norm2[n] / norm2[n - 1]) for n in range(1, N)]

    # condition number proxy: ratio of largest / smallest diagonal of Cholesky of Hankel
    Jm = np.zeros((N, N))
    for i in range(N):
        Jm[i, i] = float(a[i])
    for i in range(N - 1):
        Jm[i, i + 1] = Jm[i + 1, i] = float(b[i + 1])
    w, _ = np.linalg.eigh(Jm)
    u = np.sort(w)[::-1]
    y = u * float(Y1)
    gam = np.where(y > 0, 1.0 / np.sqrt(np.abs(y)), np.nan)

    errs = []
    for k in range(min(N, 15)):
        if k < len(gtrue):
            errs.append(abs(gam[k] - gtrue[k]) / gtrue[k])
        else:
            errs.append(np.nan)

    line = '  N=%2d  ' % N
    for k in range(max(0, N - 6), min(N, 13)):
        line += 'x%d=%.1e  ' % (k + 1, errs[k])
    print(line, flush=True)
    print('        b[1]=%.3e b[N-1]=%.3e  ratio=%.2e' % (float(b[1]), float(b[N - 1]), float(b[N - 1] / b[1])), flush=True)
    rows.append((N, errs, None))

print('\n\n===== rel error table (N=20..30) =====')
hdr = '  N   '
for k in range(6, 14):
    hdr += '    x%-2d  ' % (k + 1)
print(hdr)
for N, errs, wall in rows:
    if errs is None:
        print('  %2d   WALL at n=%d' % (N, wall))
        continue
    s = '  %2d  ' % N
    for k in range(5, 13):
        s += ('  %.1e' % errs[k]) if k < len(errs) and not np.isnan(errs[k]) else '     -    '
    print(s)

json.dump([[N, (e if e else None), w] for N, e, w in rows],
          open(r'C:\proj2\_rh14_zeroside\_probe_57g_n30.json', 'w'),
          default=lambda o: [float(x) if not (isinstance(x, float) and np.isnan(x)) else None for x in o])