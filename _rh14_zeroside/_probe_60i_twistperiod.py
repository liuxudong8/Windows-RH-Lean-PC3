# -*- coding: utf-8 -*-
"""60i：正确的 quadratic twist（在 a1..a6 上做，再重新配方消 x^2）"""
import mpmath as mp

mp.mp.dps = 30
# 61a1: y^2 + x y = x^3 - 2 x + 1  -> a1=1,a2=0,a3=0,a4=-2,a6=1
a1, a2, a3, a4, a6 = 1, 0, 0, -2, 1


def short(a1, a2, a3, a4, a6):
    """返回短形式 y^2 = x^3 + A x + B 的 (A,B)"""
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 - a1 * a3 * a4 + 4 * a2 * a6 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    # y^2 = x^3 - 27 c4 x - 54 c6
    return -c4 / 48, -c6 / 864


def periods(A, B, tag):
    roots = mp.polyroots([1, 0, A, B], maxsteps=300, extraprec=200)
    real = sorted([r.real for r in roots if abs(r.imag) < mp.mpf('1e-15')], reverse=True)
    print('%s: A=%s B=%s  实根数=%d  根=%s' % (
        tag, mp.nstr(A, 10), mp.nstr(B, 10), len(real),
        [mp.nstr(r, 6) for r in real]))
    f = lambda x: x ** 3 + A * x + B
    out = []
    # 最大分量 [e1, inf)
    g = (lambda t, e=real[0]: 2 * t / mp.sqrt(f(e + t * t)))
    out.append(mp.quad(g, [0, 1, 3, 10, mp.inf]))
    # 若 3 实根，还有 [e3, e2] 段（f>0）
    if len(real) == 3:
        lo, hi = real[2], real[1]
        g2 = (lambda t, lo=lo: 2 * t / mp.sqrt(f(lo + t * t)))
        out.append(mp.quad(g2, [0, (hi - lo) / 2, hi - lo]))
    print('   2*int = %s' % [mp.nstr(v, 12) for v in out])
    return out


for name, d in (('61a1', 1), ('E_-3', -3), ('E_-4', -4)):
    A, B = short(a1, a2, a3, a4 * d * d, a6 * d ** 3)
    periods(A, B, name)
    print()

print('L(E,-3,1)=2.3029474055306')
print('L(E,-4,1)=1.9944109567689')
print('Lprime(61a1,1)=0.485673651427, hat h=0.079187731362, Omega*hat h 应=0.485673651427')