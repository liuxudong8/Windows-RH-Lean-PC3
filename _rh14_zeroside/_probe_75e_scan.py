# -*- coding: utf-8 -*-
"""75e：椭圆族扫描 gamma_1..gamma_20，读 delta 的一阶估计 + 阳性对照"""
import json
import time
import mpmath as mp

with open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    G = [mp.mpf(str(s)) for s in json.load(f)]

mp.mp.dps = 20


def Xi(z):
    s = mp.mpf(1) / 2 + mp.mpc(0, 1) * z
    return mp.mpf(1) / 2 * s * (s - 1) * mp.power(mp.pi, -s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def Xi_s(z, d):
    return Xi(z - mp.mpc(0, 1) * d)


def wind(a, b, M, shift):
    args = []
    step = 2 * mp.pi / M
    for k in range(M):
        th = step * k
        z = a * mp.cos(th) + mp.mpc(0, 1) * b * mp.sin(th)
        v = Xi_s(z, shift) if shift is not None else Xi(z)
        args.append(mp.arg(v))
    tot = mp.mpf(0)
    twopi = 2 * mp.pi
    for k in range(1, M):
        d = args[k] - args[k - 1]
        while d > mp.pi:
            d -= twopi
        while d < -mp.pi:
            d += twopi
        tot += d
    d = args[0] - args[-1]
    while d > mp.pi:
        d -= twopi
    while d < -mp.pi:
        d += twopi
    tot += d
    return tot / twopi


def npoints(a):
    return max(128, int(9 * float(a)))


def find_astar(g, gnext, b, shift):
    amax = gnext * mp.mpf('0.999')
    if amax <= g * mp.mpf('1.000001'):
        return None, 'no room'
    if abs(wind(g * mp.mpf('1.0000001'), b, npoints(g), shift)) > 0.5:
        return None, 'n(gamma)!=0'
    nh = wind(amax, b, npoints(amax), shift)
    if abs(nh - 2) > 0.5:
        return None, 'n(amax)=%s' % mp.nstr(nh, 4)
    lo = g * mp.mpf('1.0000001')
    hi = amax
    for _ in range(22):
        mid = (lo + hi) / 2
        if abs(wind(mid, b, npoints(mid), shift)) < 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2, 'ok'


def delta_from(g, a, b):
    x = 1 - (g / a) ** 2
    if x <= 0:
        return mp.mpf(0)
    return b * mp.sqrt(x)


B_LIST = [mp.mpf('0.3'), mp.mpf('0.1'), mp.mpf('0.03')]

t0 = time.time()
print('=== 真 Xi：delta 一阶读数（应为 0 量级）===')
print('  k    gamma_k         b=0.3            b=0.1            b=0.03')
rows = []
for k in range(20):
    g = G[k]
    gn = G[k + 1]
    cells = []
    for b in B_LIST:
        a, st = find_astar(g, gn, b, None)
        if a is None:
            cells.append('--(%s)' % st)
        else:
            cells.append(mp.nstr(delta_from(g, a, b), 4))
    print('%3d  %s  %s' % (k + 1, mp.nstr(g, 10), ''.join('%-17s' % c for c in cells)))
    rows.append(cells)

print()
print('=== 阳性对照：Xi 平移 delta=0.02，gamma_1..gamma_5 应读出 0.02 ===')
print('  k    gamma_k         b=0.3            b=0.1            b=0.03')
DD = mp.mpf('0.02')
for k in range(5):
    g = G[k]
    gn = G[k + 1]
    cells = []
    for b in B_LIST:
        a, st = find_astar(g, gn, b, DD)
        if a is None:
            cells.append('--(%s)' % st)
        else:
            cells.append(mp.nstr(delta_from(g, a, b), 4))
    print('%3d  %s  %s' % (k + 1, mp.nstr(g, 10), ''.join('%-17s' % c for c in cells)))

print()
print('耗时 %.1f s' % (time.time() - t0))