# -*- coding: utf-8 -*-
"""49n: 用推导出的 Omega 硬验，含跨越 x=1 的族；再算 W(g)。

Omega(t) = log pi - Re psi(1/4 + i t/2)

恒等式：
  Σ_ρ ĥ(γ) = ĥ(i/2)+ĥ(-i/2) - Σ_n Λ(n)/√n [h(log n)+h(-log n)] + (1/2π)∫ ĥ Ω dt
"""
import json
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 25
with open('_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    gammas = [float(x) for x in json.load(f) if float(x) > 0]

_logpi = math.log(math.pi)


def sieve_lambda(nmax):
    lam = [0.0] * (nmax + 1)
    spf = list(range(nmax + 1))
    i = 2
    while i * i <= nmax:
        if spf[i] == i:
            for j in range(i * i, nmax + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    for n in range(2, nmax + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            lam[n] = lam[m]
        elif m == 1:
            lam[n] = math.log(p)
        else:
            lam[n] = 0.0
    return lam


def omega_integral(a):
    """(1/2π)∫ e^{-a r²} [logπ - Re psi(1/4+ir/2)] dr"""
    def f(r):
        r = mp.mpf(r)
        return mp.e ** (-a * r * r) * (_logpi - mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r)))
    return float(mp.quad(f, [-mp.inf, mp.inf]) / (2 * mp.pi))


print('=== A. 恒等式硬验（ĥ=e^{-a r²}，h 中心在 0，跨越 x=1）===')
print('   a        pole        prime        Omega项      Σrhs         zero       resid')
res = []
for a in (0.006, 0.01, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 1.2):
    nmax = min(int(math.exp(min(12 * math.sqrt(a) + 2, 20))) + 2, 2000000)
    lam = sieve_lambda(nmax)
    nrm = 1.0 / math.sqrt(4 * math.pi * a)
    pole = 2.0 * math.exp(a / 4.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * 2.0 * math.exp(-u * u / (4 * a)) * nrm
    om = omega_integral(a)
    zs = 2.0 * sum(math.exp(-a * g * g) for g in gammas)
    rhs = pole - pr - om
    res.append((a, pole, pr, om, rhs, zs, zs - rhs))
    print('  %.4f  %11.6f  %11.6f  %11.6f  %11.6f  %11.6f  %9.2e'
          % (a, pole, pr, om, rhs, zs, zs - rhs))

print('\n=== B. 自相关 W(g)：零点侧独立对照 ===')
print('   σ        W(rhs)        zeroside      rel')
for sg in (0.05, 0.08, 0.10, 0.15, 0.20, 0.30, 0.50, 0.80):
    a = sg * sg
    nmax = min(int(math.exp(min(12 * sg + 2, 20))) + 2, 2000000)
    lam = sieve_lambda(nmax)
    heap = sg * math.sqrt(math.pi)
    main = 4 * math.pi * sg * sg * math.exp(sg * sg / 4.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * 2.0 * heap * math.exp(-u * u / (4 * sg * sg))
    om = 2 * math.pi * sg * sg * omega_integral(a)  # ĥ = 2πσ² e^{-σ²r²}
    W = main - pr - om
    zs = 2.0 * sum(2 * math.pi * sg * sg * math.exp(-sg * sg * g * g) for g in gammas)
    print('  %.2f  %12.6f  %12.6f  %9.2e' % (sg, W, zs, abs(W - zs) / max(abs(zs), 1e-300)))

json.dump(res, open('_probe_49n.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('\nsaved _probe_49n.json')