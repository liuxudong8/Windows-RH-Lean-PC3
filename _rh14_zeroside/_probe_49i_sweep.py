# -*- coding: utf-8 -*-
"""49i: W(g) 细扫 + 零点侧独立对照。
W(g) 只依赖 σ（h=g⋆g̃ 平移不变），与 u0 无关——这一点本身就是一个检验。
"""
import json
import math
import numpy as np

with open('_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    gammas = [float(x) for x in json.load(f) if float(x) > 0]

_lam = {}


def sieve_lambda(nmax):
    if nmax in _lam:
        return _lam[nmax]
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
    _lam[nmax] = lam
    return lam


def W_parts(sg):
    nmax = int(math.exp(12 * sg)) + 2
    lam = sieve_lambda(nmax)
    heap = sg * math.sqrt(math.pi)
    main = 2 * math.pi * sg * sg * math.exp(sg * sg / 4.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * heap * math.exp(-u * u / (4 * sg * sg))
    L = 14 * sg
    u = np.linspace(-L, L, 400000)
    kk = np.exp(-u / 2.0) / np.expm1(2.0 * u) - 1.0 / (2.0 * u)
    ar = float(np.trapezoid(heap * np.exp(-u * u / (4 * sg * sg)) * kk, u))
    return main - pr - ar, main, pr, ar


def zero_side(sg):
    return 2.0 * sum(2 * math.pi * sg * sg * math.exp(-sg * sg * g * g) for g in gammas)


print('=== W(g)=main-prime-arch 对 σ 的依赖（u0 无关） ===')
print('  σ        W          main       prime       arch       W/main     zeroside')
rows = []
for sg in (0.05, 0.07, 0.10, 0.12, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50,
           0.70, 0.90, 1.10, 1.30, 1.50):
    W, main, pr, ar = W_parts(sg)
    zs = zero_side(sg)
    rows.append(dict(sigma=sg, W=W, main=main, prime=pr, arch=ar, zeroside=zs))
    print('  %.2f  %10.6f  %10.6f  %10.6f  %10.6f  %9.4f  %10.3e'
          % (sg, W, main, pr, ar, W / main, zs))

print('\n=== 零点侧与 W 的对照（σ 小到看得见零点时）===')
print('  σ        W(prime+arch)   zeroside        rel diff')
for sg in (0.05, 0.07, 0.10, 0.12, 0.15):
    W, main, pr, ar = W_parts(sg)
    zs = zero_side(sg)
    print('  %.2f  %14.8f  %14.8f  %10.2e'
          % (sg, W, zs, abs(W - zs) / max(abs(zs), 1e-300)))

json.dump(rows, open('_probe_49i.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('\nsaved _probe_49i.json')