# -*- coding: utf-8 -*-
"""49f: 用带符号的零点项重验单侧恒等式。
g(u)=exp(-(u-u0)^2/(2σ^2)) 实，故
  ĝ(γ) = √(2π)σ exp(-σ^2 γ^2/2) exp(-i u0 γ)  —— 有相位
  配对 ρ, ρ̄ 贡献 2 Re ĝ(γ) = 2√(2π)σ exp(...) cos(u0 γ)
恒等式：
  Σ_ρ ĝ(γ_ρ) = ĝ(i/2) - Σ_n Λ(n)/√n g(log n) + ∫ e^{-u/2}g(u)/(e^{2u}-1) du
"""
import json
import math

with open('_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    gammas = [float(g) for g in json.load(f) if float(g) > 0]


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
        lam[n] = lam[m] if m % p == 0 else math.log(p)
    return lam


def g(u, u0, sg):
    return math.exp(-(u - u0) ** 2 / (2.0 * sg * sg))


def run(u0, sg):
    nmax = int(math.exp(u0 + 8 * sg)) + 2
    lam = sieve_lambda(nmax)
    norm = math.sqrt(2 * math.pi) * sg
    pole = norm * math.exp(sg * sg / 8.0 + u0 / 2.0)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * g(u, u0, sg)
    zs = 2.0 * sum(norm * math.exp(-sg * sg * gg * gg / 2.0) * math.cos(u0 * gg)
                   for gg in gammas)
    # arch: 普通积分，避开 u=0
    lo = max(u0 - 10 * sg, 1e-3)
    hi = u0 + 10 * sg
    N = 200001
    hstep = (hi - lo) / (N - 1)
    ar = 0.0
    for i in range(N):
        u = lo + i * hstep
        w = 1.0 if (i == 0 or i == N - 1) else (4.0 if i % 2 else 2.0)
        ar += w * g(u, u0, sg) * math.exp(-u / 2.0) / math.expm1(2.0 * u)
    ar *= hstep / 3.0
    rhs = pole - pr + ar
    return dict(u0=u0, sigma=sg, pole=pole, prime=pr, arch=ar,
                zero_signed=zs, rhs=rhs, diff=zs - rhs,
                rel=(zs - rhs) / abs(zs) if zs else float('nan'))


print(' u0   sig      pole        prime      arch        zero(signed)   rhs         rel')
print('-' * 104)
out = []
for u0 in (2.0, 4.0, 6.0, 8.0, 10.0):
    for sg in (0.3, 0.5, 0.8):
        r = run(u0, sg)
        out.append(r)
        print('%3.0f  %.1f  %10.5f  %10.5f  %10.2e  %12.6f  %12.6f  %9.2e'
              % (u0, sg, r['pole'], r['prime'], r['arch'],
                 r['zero_signed'], r['rhs'], r['rel']))

json.dump(out, open('_probe_49f.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('\nsaved _probe_49f.json')