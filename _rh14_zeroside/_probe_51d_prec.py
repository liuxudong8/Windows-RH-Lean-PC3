# -*- coding: utf-8 -*-
"""51d: 判定 m>=11 的 Newton 违反是数值精度还是真信号。
换三组 (dps, N, r_zeta)，看 a_m 与 margin 是否随配置漂移。"""
import mpmath as mp
import sys

CFG = [
    (60, 224, '0.40'),
    (90, 320, '0.45'),
    (90, 448, '0.35'),
]
ORDER = 60


def run(dps, N, rz):
    mp.mp.dps = dps
    r = mp.mpf(rz)

    def cauchy(f, radius, order):
        th = [2 * mp.pi * k / N for k in range(N)]
        ws = [radius * mp.expj(t) for t in th]
        vals = [f(w) for w in ws]
        out = []
        for n in range(order):
            s = mp.mpf(0)
            for k in range(N):
                s += vals[k] * mp.expj(-n * th[k])
            out.append(s / N / radius ** n)
        return out

    zc = cauchy(lambda s: mp.zeta(mp.mpf('0.5') + s), r, ORDER)
    gr = cauchy(lambda w: mp.gamma(mp.mpf('0.25') + w), mp.mpf('0.2'), ORDER)
    gc = [gr[n] / mp.mpf(2) ** n for n in range(ORDER)]
    A = [-mp.mpf(1) / 8, mp.mpf(0), mp.mpf(1) / 2]
    lb = -mp.log(mp.pi) / 2
    B = [lb ** n / mp.factorial(n) for n in range(ORDER)]

    def conv(a, b):
        o = [mp.mpf(0)] * ORDER
        for i, ai in enumerate(a):
            if ai == 0:
                continue
            for j in range(min(len(b), ORDER - i)):
                o[i + j] += ai * b[j]
        return o

    g = conv(conv(conv(A, B), gc), zc)
    pref = mp.pi ** (-mp.mpf(1) / 4)
    g = [x * pref for x in g]
    I = mp.mpc(0, 1)
    b = [(I ** n) * g[n] for n in range(ORDER)]
    a = [(-1) ** m * mp.re(b[2 * m]) for m in range(ORDER // 2)]
    return g[0], a


ref = None
for dps, N, rz in CFG:
    xi0, a = run(dps, N, rz)
    if ref is None:
        ref = a
        print('config dps=%d N=%d r=%s   Xi(0)=%s' % (dps, N, rz, mp.nstr(xi0, 18)))
        print('  m    a_m(ref)')
        for m in range(1, 20):
            print('  %2d  %s' % (m, mp.nstr(a[m], 14)))
    else:
        d = mp.mpf(0)
        print('\nconfig dps=%d N=%d r=%s   Xi(0)=%s' % (dps, N, rz, mp.nstr(xi0, 18)))
        print('  m    rel change of a_m vs ref')
        for m in range(1, 20):
            rel = abs(a[m] - ref[m]) / abs(ref[m])
            print('  %2d  %.2e' % (m, float(rel)))
        # Newton margin 对比
        print('\n  m    margin(ref)      margin(this)')
        for m in range(1, 19):
            if ref[m - 1] == 0 or ref[m + 1] == 0:
                continue
            mr = ref[m] ** 2 / (ref[m - 1] * ref[m + 1]) - mp.mpf(m + 1) / m
            mt = a[m] ** 2 / (a[m - 1] * a[m + 1]) - mp.mpf(m + 1) / m
            print('  %2d  %12.6f   %12.6f' % (m, float(mr), float(mt)))