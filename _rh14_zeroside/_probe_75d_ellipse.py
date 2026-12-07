# -*- coding: utf-8 -*-
"""75d：椭圆族围道 —— 双参数指标的跳变边界能否分离 (gamma, delta)"""
import json
import mpmath as mp

with open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    G = [float(s) for s in json.load(f)]

mp.mp.dps = 15
G1 = mp.mpf(str(G[0]))


def Xi(z):
    s = mp.mpf(1) / 2 + mp.mpc(0, 1) * z
    return mp.mpf(1) / 2 * s * (s - 1) * mp.power(mp.pi, -s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def Xi_shift(z, d):
    """把零点半平面整体下移 d：Xi(z - i d)，等价于零点 z0 -> z0 + i d"""
    return Xi(z - mp.mpc(0, 1) * d)


def winding_ellipse(a, b, M, shift, fun):
    args = []
    for k in range(M):
        th = 2 * mp.pi * k / M
        z = a * mp.cos(th) + mp.mpc(0, 1) * b * mp.sin(th)
        v = fun(z, shift) if shift is not None else fun(z)
        args.append(mp.arg(v))
    tot = mp.mpf(0)
    for k in range(1, M):
        d = args[k] - args[k - 1]
        while d > mp.pi:
            d -= 2 * mp.pi
        while d < -mp.pi:
            d += 2 * mp.pi
        tot += d
    d = args[0] - args[-1]
    while d > mp.pi:
        d -= 2 * mp.pi
    while d < -mp.pi:
        d += 2 * mp.pi
    tot += d
    return tot / (2 * mp.pi)


def find_jump(b, shift, lo, hi, M=256):
    """二分找 n 从 0 跳到 2 的 a*"""
    fun = Xi if shift is None else Xi_shift
    n_lo = winding_ellipse(lo, b, M, shift, fun)
    n_hi = winding_ellipse(hi, b, M, shift, fun)
    if abs(n_lo) > 0.5 or abs(n_hi - 2) > 0.5:
        return None, n_lo, n_hi
    for _ in range(45):
        mid = (lo + hi) / 2
        if abs(winding_ellipse(mid, b, M, shift, fun)) < 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2, n_lo, n_hi


print('gamma_1 =', mp.nstr(G1, 12))
print()
print('--- 实验 A：真 Xi（delta = 0），跳变点 a* 应与 b 无关 ---')
print('   b        a*              a*-gamma_1')
for b in (0.2, 0.5, 1.0, 2.0, 4.0, 8.0):
    a, n1, n2 = find_jump(mp.mpf(b), None, mp.mpf(11), mp.mpf(18))
    if a is None:
        print('  %5.2f   n_lo=%s n_hi=%s  (区间不含跳变)' % (b, mp.nstr(n1, 4), mp.nstr(n2, 4)))
    else:
        print('  %5.2f   %s   %s' % (b, mp.nstr(a, 12), mp.nstr(a - G1, 3)))

print()
print('--- 实验 B：平移 Xi（delta = 0.05），跳变点 a* 应随 b 变化 ---')
print('   理论 a*(b) = gamma/sqrt(1 - (delta/b)^2)')
print('   b        a*(实测)         a*(理论)         差')
D = mp.mpf('0.05')
for b in (mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('1.0'), mp.mpf('2.0'), mp.mpf('4.0'), mp.mpf(8)):
    a, n1, n2 = find_jump(b, D, mp.mpf(11), mp.mpf(18))
    th = G1 / mp.sqrt(1 - (D / b) ** 2)
    if a is None:
        print('  %5.2f   n_lo=%s n_hi=%s  (区间不含跳变)' % (float(b), mp.nstr(n1, 4), mp.nstr(n2, 4)))
    else:
        print('  %5.2f   %s   %s   %s' % (float(b), mp.nstr(a, 12), mp.nstr(th, 12), mp.nstr(a - th, 3)))