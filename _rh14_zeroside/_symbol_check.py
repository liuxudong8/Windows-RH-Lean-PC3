# -*- coding: utf-8 -*-
"""验证：theta(t)/pi + 1 与零点计数 N(t) 的偏差 S(T)，及周期长度"""
import mpmath as mp

mp.mp.dps = 30

print('%6s %18s %14s %10s' % ('n', 'gamma_n', 'theta/pi+1', 'S(n)'))
pts = []
for n in [1, 2, 3, 5, 10, 20, 50, 100, 200, 500]:
    g = mp.im(mp.zetazero(n))
    th = mp.re(mp.siegeltheta(g))
    val = th / mp.pi + 1
    S = n - val
    pts.append((float(g), float(S)))
    print('%6d %18.10f %14.8f %10.6f' % (n, g, val, S))

print()
print('间距检验：实际 gamma_{n+1}-gamma_n  vs  预测 pi/log(gamma/2pi)')
print('%6s %14s %14s %10s' % ('n', 'gap', 'pred', 'ratio'))
for n in [10, 50, 100, 200, 500, 1000]:
    g1 = mp.im(mp.zetazero(n))
    g2 = mp.im(mp.zetazero(n + 1))
    gap = g2 - g1
    pred = mp.pi / mp.log(g1 / (2 * mp.pi))
    print('%6d %14.9f %14.9f %10.6f' % (n, gap, pred, gap / pred))

# 周期 L 与两倍间距的比
print()
print('准周期 L=2pi/logN 与 2*d 的比')
for T in [100, 1000, 1e4, 1e6, 1e9]:
    N = (T / (2 * mp.pi)) ** 0.5
    L = 2 * mp.pi / mp.log(N)
    d = 2 * mp.pi / mp.log(T / (2 * mp.pi))
    print('  T=%9.1e   L/d = %.4f' % (T, L / d))


