# -*- coding: utf-8 -*-
"""49o: W(g) 的 σ 扫描与相消深度。W = main - prime - omega，三项目前都可比。"""
import json
import math
import mpmath as mp

mp.mp.dps = 25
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


def omega(a):
    def f(r):
        r = mp.mpf(r)
        return mp.e ** (-a * r * r) * (_logpi - mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r)))
    return float(mp.quad(f, [-mp.inf, mp.inf]) / (2 * mp.pi))


rows = []
print('   σ        main        prime       omega        W          W/main')
for sg in (0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.15, 0.18, 0.20, 0.25, 0.30):
    a = sg * sg
    nmax = int(math.exp(min(12 * sg + 2, 18))) + 2
    lam = sieve_lambda(nmax)
    heap = sg * math.sqrt(math.pi)
    main = 4 * math.pi * a * math.exp(a / 4.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * 2.0 * heap * math.exp(-u * u / (4 * a))
    om = 2 * math.pi * a * omega(a)
    W = main - pr - om
    rows.append(dict(sigma=sg, main=main, prime=pr, omega=om, W=W))
    print('  %.2f  %10.6f  %10.6f  %10.6f  %10.6f  %9.2e'
          % (sg, main, pr, om, W, W / main))

json.dump(rows, open('_probe_49o.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('\nsaved _probe_49o.json')