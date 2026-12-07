# -*- coding: utf-8 -*-
"""60c: 直接求 H_t 的零点（不用 Hankel）。

H_t(z) = sum_k C_k(t) z^{2k},  y = z^2,  P(y) = sum_k C_k y^k
z 实 <=> y 正实。
t=0 时 P 的根应等于 gamma_k^2。
"""
import json
import os
import mpmath as mp

mp.mp.dps = 60
BASE = r'C:\proj2\_rh14_zeroside'
K = 22

d = json.load(open(os.path.join(BASE, '_probe_57_p_n50.json'), encoding='utf-8'))
if isinstance(d, dict):
    for key in ('p', 'pj', 'p_j', 'coeffs', 'moments'):
        if key in d:
            d = d[key]
            break
p = [mp.mpf(str(x)) for x in d]
P = [mp.mpf(0)] + p
JD = len(P) - 1

S = [mp.mpf(1)]
for k in range(1, min(JD, 92) + 1):
    acc = mp.mpf(0)
    for j in range(1, k + 1):
        acc += (-P[j]) * S[k - j]
    S.append(acc / k)


def build_C(t, nmax):
    C = []
    for k in range(nmax + 1):
        acc = mp.mpf(0)
        for j in range(0, min(JD, len(S) - 1) - k + 1):
            acc += ((-1) ** j) * (t ** j) / mp.factorial(j) \
                   * mp.factorial(2 * k + 2 * j) / mp.factorial(2 * k) * S[k + j]
        C.append(acc)
    return C


gamma1sq = mp.mpf('14.1347251417346937904572519835624702707842571156992431756855674601499634298092567649490103931715760') ** 2
print('gamma_1^2 =', mp.nstr(gamma1sq, 20))

print('\n  t     roots of P(y)  (should start ~ gamma_k^2, positive real)')
for tv in [0.0, 0.05, 0.1, 0.2, 0.3]:
    t = mp.mpf(str(tv))
    C = build_C(t, K)
    c0 = C[0]
    poly = [C[k] / c0 for k in range(K + 1)]
    try:
        roots = mp.polyroots(poly, maxsteps=200, extraprec=400)
    except Exception as e:
        print('t=%.2f  polyroots FAIL %s' % (tv, e))
        continue
    roots = sorted(roots, key=lambda r: abs(r))
    print('\nt = %.2f' % tv)
    print('   k    Re(y)              Im(y)/|y|      |y|')
    for i, r in enumerate(roots[:6]):
        yr = mp.mpf(r.real)
        yi = mp.mpf(r.imag)
        print('  %2d  %18.10f  %12.4e  %.6e' % (i + 1, float(yr), float(abs(yi) / abs(r)), float(abs(r))))
    # 统计：正实根的个数、最大虚部相对量
    npos = sum(1 for r in roots if abs(mp.imag(r)) < mp.mpf('1e-25') * abs(r) and mp.re(r) > 0)
    maxrel = max(float(abs(mp.imag(r)) / abs(r)) for r in roots)
    print('  -> positive-real roots: %d / %d ; max |Im|/|y| = %.3e' % (npos, len(roots), maxrel))