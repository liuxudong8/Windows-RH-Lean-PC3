# -*- coding: utf-8 -*-
"""49h: 修正后的单侧恒等式验证 + 自相关形式 W(g) 的对象层计算。

恒等式（符号已定）：
  Σ_ρ ĝ(γ_ρ) = ĝ(i/2) − Σ_n Λ(n)/√n g(log n) − ∫ e^{-u/2} g(u)/(e^{2u}−1) du

自相关（h = g⋆g̃，ĝ 取 |·|²）：
  W(g) = Σ_ρ |ĝ(γ_ρ)|²
       = ĝ(i/2)ĝ(−i/2) − Σ_n Λ(n)/√n h(log n) − PV∫ e^{-u/2} h(u)/(e^{2u}−1) du
  h 偶，故 PV 用 ∫ h(u)[e^{-u/2}/(e^{2u}−1) − 1/(2u)] du 计算。
"""
import json
import math
import numpy as np

with open('_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    gammas = [float(x) for x in json.load(f) if float(x) > 0]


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


def check_identity(u0, sg):
    nmax = int(math.exp(u0 + 8 * sg)) + 2
    lam = sieve_lambda(nmax)
    norm = math.sqrt(2 * math.pi) * sg
    pole = norm * math.exp(sg * sg / 8.0 + u0 / 2.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * math.exp(-(u - u0) ** 2 / (2 * sg * sg))
    zs = 0.0
    for gg in gammas:
        zs += 2.0 * norm * math.exp(-sg * sg * gg * gg / 2.0) * math.cos(u0 * gg)
    lo, hi = max(u0 - 10 * sg, 1.0e-3), u0 + 10 * sg
    u = np.linspace(lo, hi, 200001)
    k = np.exp(-u / 2.0) / np.expm1(2.0 * u)
    ar = float(np.trapezoid(np.exp(-(u - u0) ** 2 / (2 * sg * sg)) * k, u))
    rhs = pole - pr - ar
    return dict(u0=u0, sigma=sg, pole=pole, prime=pr, arch=ar,
                zero=zs, rhs=rhs, resid=zs - rhs,
                rel=abs(zs - rhs) / abs(zs) if zs else float('nan'))


print('=== A. 单侧恒等式（修正后） ===')
print(' u0   sig      zero(signed)     rhs            resid        rel')
out = []
for u0 in (2.0, 4.0, 6.0, 8.0, 10.0, 12.0):
    for sg in (0.2, 0.3, 0.5, 0.8):
        r = check_identity(u0, sg)
        out.append(r)
        print('%3.0f  %.1f  %14.8f  %14.8f  %11.2e  %9.2e'
              % (u0, sg, r['zero'], r['rhs'], r['resid'], r['rel']))


def W_of_g(u0, sg):
    nmax = int(math.exp(10 * sg)) + 2
    lam = sieve_lambda(nmax)
    # h(u) = σ√π exp(-u²/(4σ²))
    heap = sg * math.sqrt(math.pi)
    h = lambda u: heap * np.exp(-u * u / (4 * sg * sg))
    main = 2 * math.pi * sg * sg * math.exp(sg * sg / 4.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * h(u)
    L = 12 * sg
    u = np.linspace(-L, L, 400001)
    kk = np.exp(-u / 2.0) / np.expm1(2.0 * u) - 1.0 / (2.0 * u)
    ar = float(np.trapezoid(h(u) * kk, u))
    return main - pr - ar, main, pr, ar


print('\n=== B. 自相关形式 W(g)（零点侧不参与计算） ===')
print(' u0   sig      W(g)          main=ĝ(i/2)ĝ(-i/2)   prime        arch')
out2 = []
for sg in (0.2, 0.3, 0.5, 0.8, 1.2):
    for u0 in (1.0, 2.0, 4.0, 8.0, 16.0):
        W, main, pr, ar = W_of_g(u0, sg)
        out2.append(dict(u0=u0, sigma=sg, W=W, main=main, prime=pr, arch=ar))
        print('%3.0f  %.1f  %13.6f  %13.6f  %13.6f  %13.6f'
              % (u0, sg, W, main, pr, ar))

json.dump({'identity': out, 'W': out2},
          open('_probe_49h.json', 'w', encoding='utf-8'),
          indent=1, ensure_ascii=False)
print('\nsaved _probe_49h.json')