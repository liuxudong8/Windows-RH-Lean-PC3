# -*- coding: utf-8 -*-
"""57i: push the wall. resample at 200 digits, M=4096, NJ=90, scan N=20..40.
   Hypothesis: n_max ~= digits/2.77, so 200 digits should reach N~72."""
import os
import json
import mpmath as mp
import numpy as np

DPS_SAMPLE = 250
NDIG_STORE = 200
CHUNK = 128
M = 4096
NJ = 90
R = mp.mpf(12)
CDIR = r'C:\proj2\_rh14_zeroside\_57i_chunks'
PCACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p_n40.json'
os.makedirs(CDIR, exist_ok=True)

mp.mp.dps = DPS_SAMPLE


def Xi(t):
    s = mp.mpf('0.5') + mp.mpc(0, 1) * t
    return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


print('=== sampling M=%d at %d digits (chunk=%d) ===' % (M, NDIG_STORE, CHUNK), flush=True)
for c0 in range(0, M, CHUNK):
    f = os.path.join(CDIR, 'c_%05d.json' % c0)
    if os.path.exists(f):
        continue
    vals = []
    for k in range(c0, min(c0 + CHUNK, M)):
        th = 2 * mp.pi * k / M
        t = R * mp.exp(mp.mpc(0, 1) * th)
        lg = mp.log(Xi(t))
        vals.append([mp.nstr(mp.re(lg), NDIG_STORE), mp.nstr(mp.im(lg), NDIG_STORE)])
    json.dump(vals, open(f, 'w'))
    print('  chunk %5d / %d' % (c0, M), flush=True)

if os.path.exists(PCACHE):
    p = [mp.mpf(s) for s in json.load(open(PCACHE))]
    print('loaded %d moments' % len(p))
else:
    re, im = [], []
    for c0 in range(0, M, CHUNK):
        for a, b in json.load(open(os.path.join(CDIR, 'c_%05d.json' % c0))):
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
    print('=== DFT NJ=%d at %d digits ===' % (NJ, DPS_SAMPLE), flush=True)
    for j in range(1, NJ + 1):
        n = 2 * j
        S = mp.mpc(0)
        for k in range(M):
            S += logv[k] * (om[k] ** n)
        p.append(mp.re(-j * (S / M) / R ** (2 * j)))
        if j % 15 == 0:
            print('  moment %d' % j, flush=True)
    json.dump([mp.nstr(x, NDIG_STORE) for x in p], open(PCACHE, 'w'))
    print('cached %d moments' % len(p))

# ---------- scan ----------
mp.mp.dps = 420
Y1 = mp.mpf(1) / mp.mpf('14.1347251417346937904572519835624702707842571156992431756855674601499634298092567649490103931715760') ** 2
gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:15], dtype=float)
NMAX = 40
m = [mp.re(p[j] / (p[0] * Y1 ** j)) for j in range(2 * NMAX)]

print('\n=== building P_n up to n=%d ===' % (NMAX - 1), flush=True)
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
    if n % 5 == 0:
        print('  P_%d done' % n, flush=True)

print('\n n   norm2_n        canc        b_n')
rows = []
b_list = [mp.mpf(0)]
for N in range(2, NMAX + 1):
    pass

norm2 = []
for n in range(NMAX):
    c = Ps[n]
    s = mp.mpf(0)
    abssum = mp.mpf(0)
    for i in range(n + 1):
        for j2 in range(n + 1):
            t = c[i] * c[j2] * m[i + j2]
            s += t
            abssum += abs(t)
    norm2.append(s)
    canc = (abssum / abs(s)) if s != 0 else mp.inf
    if n == 0:
        bstr = '-'
    elif norm2[n - 1] > 0 and s > 0:
        b_list.append(mp.sqrt(s / norm2[n - 1]))
        bstr = mp.nstr(b_list[-1], 8)
    else:
        b_list.append(mp.mpf(0))
        bstr = 'BAD'
    if n >= 20:
        print(' %2d  %s  %s  %s' % (n, mp.nstr(s, 8), mp.nstr(canc, 6), bstr), flush=True)

print('\n=== rel error table ===')
hdr = '  N   '
for k in range(5, 13):
    hdr += '   x%-2d  ' % (k + 1)
print(hdr)
for N in range(20, NMAX + 1):
    if any(norm2[n] <= 0 for n in range(1, N)):
        print('  %2d   WALL' % N)
        continue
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
        Jm[i, i + 1] = Jm[i + 1, i] = float(b_list[i + 1])
    w, _ = np.linalg.eigh(Jm)
    u = np.sort(w)[::-1]
    y = u * float(Y1)
    gam = np.where(y > 0, 1.0 / np.sqrt(np.abs(y)), np.nan)

    line = '  %2d  ' % N
    for k in range(5, 13):
        if k < len(gtrue) and k < N:
            line += '  %.1e' % (abs(gam[k] - gtrue[k]) / gtrue[k])
        else:
            line += '     -   '
    print(line, flush=True)
    if N in (25, 30, 35, 40):
        print('        nodes: ' + '  '.join('%.6f' % x for x in gam[:12]))