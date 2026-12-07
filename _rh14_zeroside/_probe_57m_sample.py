# -*- coding: utf-8 -*-
"""57m: N=50 sampling. M=8192, 400 digits, parallel over 8 workers."""
import os
import json
import sys
import mpmath as mp

M = 8192
NJ = 100
R_STR = '12'
DPS = 450
NDIG = 400
CHUNK = 256
CDIR = r'C:\proj2\_rh14_zeroside\_57m_chunks'
PCACHE = r'C:\proj2\_rh14_zeroside\_probe_57_p_n50.json'
os.makedirs(CDIR, exist_ok=True)


def Xi(t):
    s = mp.mpf('0.5') + mp.mpc(0, 1) * t
    return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def work(c0):
    f = os.path.join(CDIR, 'c_%05d.json' % c0)
    if os.path.exists(f):
        return 'skip %d' % c0
    mp.mp.dps = DPS
    R = mp.mpf(R_STR)
    out = []
    for k in range(c0, min(c0 + CHUNK, M)):
        th = 2 * mp.pi * k / M
        t = R * mp.exp(mp.mpc(0, 1) * th)
        lg = mp.log(Xi(t))
        out.append([mp.nstr(mp.re(lg), NDIG), mp.nstr(mp.im(lg), NDIG)])
    json.dump(out, open(f, 'w'))
    return 'done %d' % c0


if __name__ == '__main__':
    import time
    from multiprocessing import Pool
    t0 = time.time()
    jobs = list(range(0, M, CHUNK))
    with Pool(8) as pool:
        for r in pool.imap_unordered(work, jobs):
            print('  %s   [%.0fs]' % (r, time.time() - t0), flush=True)

    # ---- DFT ----
    if os.path.exists(PCACHE):
        print('moments cached')
        sys.exit(0)
    mp.mp.dps = DPS
    R = mp.mpf(R_STR)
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
    print('DFT NJ=%d M=%d' % (NJ, M), flush=True)
    for j in range(1, NJ + 1):
        n = 2 * j
        S = mp.mpc(0)
        for k in range(M):
            S += logv[k] * (om[k] ** n)
        p.append(mp.re(-j * (S / M) / R ** (2 * j)))
        if j % 20 == 0:
            print('  j=%d  [%.0fs]' % (j, time.time() - t0), flush=True)
    json.dump([mp.nstr(x, NDIG) for x in p], open(PCACHE, 'w'))
    print('cached %d moments, total %.0fs' % (len(p), time.time() - t0))