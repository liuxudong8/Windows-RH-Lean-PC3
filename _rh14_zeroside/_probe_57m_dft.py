# -*- coding: utf-8 -*-
"""57m-dft: recompute DFT from cached chunks with recurrence (no pow)."""
import os
import json
import time
import mpmath as mp

M = 8192
NJ = 100
R = mp.mpf('12')
DPS = 450
NDIG = 400
CHUNK = 256
CDIR = r'C:\proj2\_rh14_zeroside\_57m_chunks'
PCACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p_n50.json'

mp.mp.dps = DPS
t0 = time.time()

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
w2 = [mp.exp(mp.mpc(0, -4) * mp.pi * k / M) for k in range(M)]   # om[k]^2
cur = list(w2)                                                    # n = 2

p = []
for j in range(1, NJ + 1):
    S = mp.mpc(0)
    for k in range(M):
        S += logv[k] * cur[k]
    p.append(mp.re(-j * (S / M) / R ** (2 * j)))
    if j < NJ:
        for k in range(M):
            cur[k] = cur[k] * w2[k]
    if j % 20 == 0:
        print('  j=%d  [%.0fs]' % (j, time.time() - t0), flush=True)

json.dump([mp.nstr(x, NDIG) for x in p], open(PCACHE, 'w'))
print('cached %d moments in %.0fs' % (len(p), time.time() - t0))
print('p1 =', mp.nstr(p[0], 15))
print('p50 =', mp.nstr(p[49], 8))
print('p100 =', mp.nstr(p[99], 8))