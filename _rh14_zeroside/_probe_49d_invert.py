# -*- coding: utf-8 -*-
"""49d: 从数值反演 archimedean 泛函的形状 Omega(r)。

恒等式（结构固定，只有 Omega 未知）：
  2Σ_γ ĥ(γ) = ĥ(i/2)+ĥ(−i/2) − Σ_n Λ(n)/√n [h(log n)+h(−log n)] − (1/2π)∫ ĥ(r) Omega(r) dr
取 ĥ(r)=e^{-a r²}，则 (1/2π)∫ ĥ Omega = A(a)，A(a) 全部可在数值上算出。
令 t=r², w(t)=Omega(√t)/(2√t)，则
  2π A(a) = ∫_0^∞ e^{-a t} w(t) dt        —— w 的 Laplace 变换
对 w 在网格上做 Tikhonov 反演，再回代 Omega(r)=2r w(r²)。
"""
import json
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 30
np.random.seed(0)

with open('_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    gammas = [float(g) for g in json.load(f) if float(g) > 0]

_lam_cache = {}


def sieve_lambda(nmax):
    if nmax in _lam_cache:
        return _lam_cache[nmax]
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
    _lam_cache[nmax] = lam
    return lam


def A_of_a(a, umax_mult=120.0):
    umax = math.sqrt(umax_mult * a) + 0.5
    nmax = min(int(math.exp(umax)) + 2, 2000000)
    lam = sieve_lambda(nmax)
    pole = 2.0 * math.exp(a / 4.0)
    pr = 0.0
    nrm = 1.0 / math.sqrt(4.0 * math.pi * a)
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * 2.0 * math.exp(-u * u / (4 * a)) * nrm
    zs = 2.0 * sum(math.exp(-a * g * g) for g in gammas)
    return pole - pr - zs, pole, pr, zs


print('step 1: 采 A(a)')
a_list = list(np.exp(np.linspace(math.log(0.006), math.log(1.2), 26)))
data = []
for a in a_list:
    A, pole, pr, zs = A_of_a(float(a))
    data.append((float(a), A, pole, pr, zs))
    print('  a=%.5f  A=%12.6f  pole=%9.5f  prime=%9.5f  zero=%9.2e'
          % (a, A, pole, pr, zs))

print('\nstep 2: Tikhonov 反演 w(t)')
# t 网格（对数）
Nt = 40
tgrid = np.exp(np.linspace(math.log(0.02), math.log(80.0), Nt))
Avec = np.array([2 * math.pi * d[1] for d in data])
M = np.array([[math.exp(-d[0] * t) * t for t in tgrid] for d in data])  # ∫ e^{-at} w dt ≈ Σ w_i e^{-a t_i} Δt, 吸到 w 里
Ast = np.array([[math.exp(-d[0] * t) for t in tgrid] for d in data])


def solve(lam_reg):
    AtA = Ast.T @ Ast + lam_reg * np.eye(Nt)
    Atb = Ast.T @ Avec
    return np.linalg.solve(AtA, Atb)


best = None
for lam_reg in (1e-8, 1e-6, 1e-4, 1e-2, 1e-1, 1.0, 10.0):
    w = solve(lam_reg)
    pred = Ast @ w
    res = np.linalg.norm(pred - Avec) / np.linalg.norm(Avec)
    rough = np.linalg.norm(np.diff(w, 2))
    print('  lambda=%8.1e  relres=%.3e  smooth=%.3e' % (lam_reg, res, rough))
    if best is None or res < 0.02:
        best = (lam_reg, w, res)

lam_reg, w, res = best
print('  选定 lambda=%.1e, relres=%.3e' % (lam_reg, res))

# Omega(r) = 2 r w(r²)，用 t 网格 + 中点权重换算成 r 网格上的值
print('\nstep 3: 反演出的 Omega(r) 与候选比较')
print('     r        Omega_rec     Re psi(1/4+ir/2)    diff')
rows = []
for i, t in enumerate(tgrid):
    r = math.sqrt(t)
    if r > 9:
        continue
    om = 2.0 * r * w[i] * (t)  # w 已含 Δt 归一，这里只做换算因子
    ps = float(mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r)))
    rows.append({'r': r, 'omega': om, 'repsi': ps})
    print('  %6.3f  %13.5f  %16.5f  %10.5f' % (r, om, ps, om - ps))

json.dump({'data': data, 'inversion': rows, 'relres': res, 'lambda': lam_reg},
          open('_probe_49d.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('\nsaved _probe_49d.json')