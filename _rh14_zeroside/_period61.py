# -*- coding: utf-8 -*-
"""61a1 的 -3 twist 实周期：核对 1.9687 的来源"""
import mpmath as mp
mp.mp.dps = 40


def period_A_B(A, B, label):
    roots = mp.polyroots([mp.mpf(1), mp.mpf(0), A, B], maxsteps=300, extraprec=200)
    reals = sorted([r.real for r in roots if abs(r.imag) < mp.mpf('1e-15')])
    if not reals:
        print(label, 'no real root'); return None
    e1 = reals[-1]
    g = lambda z: 1 / mp.sqrt(z**3 + A*z + B)
    try:
        Om = 2 * mp.quad(g, [e1, e1 + 1, 10, 100, mp.inf])
    except Exception as ex:
        print(label, 'quad fail', ex); return None
    print('%-28s roots=%s  Omega=%s' % (label, [mp.nstr(r, 10) for r in reals], mp.nstr(Om, 22)))
    return Om


# 61a1: y^2 + xy = x^3 - 2x + 1  ->  y^2 = x^3 + (1/4)x^2 - 2x + 1
# 平移 x = z - 1/12 消去 x^2 项（a2=1/4 => shift = -a2/3 = -1/12）
def short_from_a2a4a6(a2, a4, a6, label):
    s = -a2 / 3
    A = a4 - a2*a2/3
    B = a6 - a2*a4/3 + 2*a2**3/27
    return period_A_B(A, B, label)


print('=== 正确 twist: a2*D, a4*D^2, a6*D^3, D=-3 ===')
short_from_a2a4a6(mp.mpf(1)/4*(-3), mp.mpf(-2)*9, mp.mpf(1)*(-27), 'E^-3 correct')

print('')
print('=== 错误模型：a2 忘了 twist（保留 1/4） ===')
Om_wrong = short_from_a2a4a6(mp.mpf(1)/4, mp.mpf(-2)*9, mp.mpf(1)*(-27), 'a2 not twisted')
if Om_wrong:
    print('Om_wrong/2 =', mp.nstr(Om_wrong/2, 20), ' <- 对照记忆中的 1.169767')

print('')
print('=== 错误模型候选 ===')
short_from_a2a4a6(mp.mpf(1)/4, mp.mpf(-2)*(-3), mp.mpf(1)*(-3), 'a4*D, a6*D')
short_from_a2a4a6(mp.mpf(1)/4, mp.mpf(-2)*(-3), mp.mpf(1)*(-27), 'a4*D, a6*D^3')
short_from_a2a4a6(mp.mpf(1)/4, mp.mpf(-2)*9, mp.mpf(1)*(-3), 'a4*D^2, a6*D')

print('')
L = mp.mpf('2.3029474055305722151592535570652930699592250694935')
Om61 = mp.mpf('6.1331931483945342109501160460435388216')
print('L =', mp.nstr(L, 24))
print('Omega_61 =', mp.nstr(Om61, 24))
print('Omega_61/sqrt3 =', mp.nstr(Om61/mp.sqrt(3), 18))
print('Omega_61/(2sqrt3) =', mp.nstr(Om61/(2*mp.sqrt(3)), 18))
print('L/1.96874 =', mp.nstr(L/mp.mpf('1.96874'), 18), ' <- 要得到 1.9687 所需的分母')
print('target ratio: 1.169767 vs correct 1.1514737, 相对偏差 =',
      mp.nstr((mp.mpf('1.169767')/mp.mpf('1.1514737027652861') - 1) * 100, 8), '%')