# -*- coding: utf-8 -*-
"""49m: 由 x 空间核经 Fourier 对偶反解 Omega，检验它是否等于 Re psi(1/4+ir/2) - log pi。

推导：
  x 空间（已验到 1e-14）：对 u>0 支撑的 h，
     Phi(h) = -∫_0^∞ e^{-u/2} h(u) / (e^{2u}-1) du
  r 空间：Phi(h) = (1/2π)∫ H(r) omega(r) dr,  H = h 的 Fourier 变换
  两式对一切这样的 h 成立 ⟹ 核
     kappa_e(u) = -e^{-u/2}/(e^{2u}-1)   (u>0, 偶延拓)
     即 Phi(h) = ∫ h(u) kappa_e(u) du
  omega(r) = ∫ kappa_e(u) e^{iru} du = -2∫_0^∞ kappa_e(u) cos(ru) du  (+ 常数)
  kappa_e 在 u=0 有 1/(2u) 奇点，按 1/(2u)e^{-u} 减去（这对应 r 空间加常数，不影响形状）。
"""
import math
import mpmath as mp

mp.mp.dps = 25


def kappa_e(u):
    if u == 0:
        return 0.75
    return -math.exp(-u / 2.0) / math.expm1(2.0 * u)


def g_reg(u):
    """去奇点后的核：u->0 极限 3/4"""
    if u < 1e-12:
        return 0.75
    if u > 40.0:
        return 0.0
    return kappa_e(u) + math.exp(-u) / (2.0 * u)


def omega_num(r):
    f = lambda u: g_reg(float(u)) * mp.cos(mp.mpf(r) * u)
    return float(-2.0 * mp.quad(f, [0, mp.inf]))


print('  r      omega_num     Re psi(1/4+ir/2)   diff (应为常数)')
rows = []
for r in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0):
    om = omega_num(r)
    ps = float(mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r)))
    rows.append((r, om, ps, om - ps))
    print('  %4.2f  %12.5f  %15.5f  %12.5f' % (r, om, ps, om - ps))

d = [x[3] for x in rows]
print('\n差额：min=%.5f max=%.5f  极差=%.5f' % (min(d), max(d), max(d) - min(d)))

print('\n参考：log pi=%.6f  log(4pi)=%.6f  gamma=%.6f  log2=%.6f'
      % (math.log(math.pi), math.log(4 * math.pi), 0.5772156649, math.log(2)))