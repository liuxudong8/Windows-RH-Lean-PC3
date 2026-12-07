# -*- coding: utf-8 -*-
"""60h：twist 曲线实周期（修正求根）"""
import mpmath as mp

mp.mp.dps = 30
A0 = mp.mpf(-97) / 48
B0 = mp.mpf(1009) / 864


def periods(A, B):
    roots = mp.polyroots([1, 0, A, B], maxsteps=200, extraprec=100)
    real = sorted([r.real for r in roots if abs(r.imag) < 1e-20], reverse=True)
    if not real:
        return None, None, 0
    e1 = real[0]
    f = lambda x: x ** 3 + A * x + B
    val = 2 * mp.quad(lambda t: 2 * t / mp.sqrt(f(e1 + t * t)), [0, 1, 3, 10, mp.inf])
    return e1, val, len(real)


for name, A, B in (
    ('61a1', A0, B0),
    ('E_-3', A0 * 9, B0 * (-27)),
    ('E_-4', A0 * 16, B0 * (-64)),
):
    e1, om, nr = periods(A, B)
    print('%s: A=%s B=%s  实根数=%d' % (name, mp.nstr(A, 10), mp.nstr(B, 10), nr))
    if e1 is None:
        print('  无实根')
    else:
        print('  e1=%s  Omega+(最大分量)=%s' % (mp.nstr(e1, 10), mp.nstr(om, 12)))
    print()

print('L(E,-3,1)=2.3029474055306   L(E,-4,1)=1.9944109567689')
print('若 L=Omega*A（A=整数），Omega 应为这些值或其倍数')