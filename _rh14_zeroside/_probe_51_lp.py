# -*- coding: utf-8 -*-
"""51 试水：Xi 的 Taylor 系数 -> LP 类必要条件（Newton 不等式 / log-concavity）。

Xi(t) = xi(1/2 + i t) 偶、实，展开 Xi(t) = sum_m b_{2m} t^{2m}。
若 Xi 属 LP 类（零点全实，等价 RH），则 g~(z) = sum (-1)^m b_{2m} z^m 零点全负实，
其系数 a_m = (-1)^m b_{2m} 必满足 Newton:  a_m^2 >= a_{m-1} a_{m+1} (m+1)/m。
违反即 RH 假。系数由 Cauchy 积分得，全程不用零点。

组装: xi(1/2+z) = (1/2)(z^2-1/4) * pi^{-1/4} * exp(-z log pi/2)
                     * Gamma(1/4 + z/2) * zeta(1/2+z)
"""
import mpmath as mp

mp.mp.dps = 70
N = 224          # Cauchy 采样点
ORDER = 100      # 阶数上限


def cauchy_coeffs(f, radius, order, N):
    """c_n = (1/2pi i) ∮ f(center+z) z^{-n-1} dz, center = 0."""
    thetas = [2 * mp.pi * k / N for k in range(N)]
    ws = [radius * mp.expj(th) for th in thetas]
    vals = [f(w) for w in ws]
    cs = []
    for n in range(order):
        s = mp.mpf(0)
        for k in range(N):
            s += vals[k] * mp.expj(-n * thetas[k])
        cs.append(s / N / radius ** n)
    return cs


print('Cauchy: zeta on |z|=0.4 ...')
zc = cauchy_coeffs(lambda s: mp.zeta(mp.mpf('0.5') + s), mp.mpf('0.4'), ORDER, N)
print('Cauchy: Gamma(1/4+w) on |w|=0.2 ...')
gc_raw = cauchy_coeffs(lambda w: mp.gamma(mp.mpf('0.25') + w), mp.mpf('0.2'), ORDER, N)
gc = [gc_raw[n] / mp.mpf(2) ** n for n in range(ORDER)]

# A = (1/2)(z^2 - 1/4)
A = [-mp.mpf(1) / 8, mp.mpf(0), mp.mpf(1) / 2]
# B = exp(-z log pi / 2)
lb = -mp.log(mp.pi) / 2
B = [lb ** n / mp.factorial(n) for n in range(ORDER)]


def conv(a, b, order):
    r = [mp.mpf(0)] * order
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), order - i)
        for j in range(lim):
            r[i + j] += ai * b[j]
    return r


g = conv(conv(conv(A, B, ORDER), gc, ORDER), zc, ORDER)
pref = mp.pi ** (-mp.mpf(1) / 4)
g = [x * pref for x in g]

print('\nXi(0) = %s   (known 0.4971207781883141)' % mp.nstr(g[0], 18))

I = mp.mpc(0, 1)
b = [(I ** n) * g[n] for n in range(ORDER)]

print('\n  n     Re(b_n)            Im(b_n)/|b_n|')
for n in list(range(0, 13)) + [20, 30, 40, 60, 80, 99]:
    bn = b[n]
    rel = abs(mp.im(bn)) / mp.mpf(abs(bn)) if abs(bn) > 0 else mp.mpf(0)
    print('  %3d  %-22s %.2e' % (n, mp.nstr(mp.re(bn), 14), float(rel)))

M = ORDER // 2
a = [(-1) ** m * mp.re(b[2 * m]) for m in range(M)]
print('\n  m     a_m=(-1)^m b_2m        a_m>0?    Newton ratio - (m+1)/m')
ratio = []
for m in range(1, M - 1):
    if a[m - 1] == 0 or a[m + 1] == 0:
        continue
    r = a[m] ** 2 / (a[m - 1] * a[m + 1]) - mp.mpf(m + 1) / m
    ratio.append((m, r))
    if m <= 20 or m % 5 == 0:
        print('  %3d  %-22s %-8s %s' % (m, mp.nstr(a[m], 12), a[m] > 0, mp.nstr(r, 8)))

if ratio:
    worst = min(ratio, key=lambda t: t[1])
    print('\nmin Newton margin: m=%d, value=%s' % (worst[0], mp.nstr(worst[1], 8)))
    neg = [t for t in ratio if t[1] < 0]
    print('violations: %d' % len(neg))
    # 前几阶截断多项式求根，与 gamma_k^2 对照
    print('\nroots of truncated g (deg 10) vs gamma_k^2:')
    cs10 = [a[m] for m in range(min(11, M))]
    try:
        rts = mp.polyroots(cs10, maxsteps=200, extraprec=100)
        rts = sorted([mp.re(r) for r in rts if abs(mp.im(r)) < mp.mpf('1e-12')])
        for i, r in enumerate(rts[:6]):
            print('   root %d = %-18s sqrt = %-16s gamma_%d = %s'
                  % (i + 1, mp.nstr(r, 10), mp.nstr(mp.sqrt(r), 10), i + 1,
                     mp.nstr(mp.mpf([14.1347251417347, 21.0220396387716, 25.0108575801457,
                                     30.4248761258595, 32.9350615877392, 37.5861781588257][i]), 10)))
    except Exception as e:
        print('  polyroots failed:', e)