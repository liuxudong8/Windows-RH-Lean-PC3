# -*- coding: utf-8 -*-
"""
49b: 用类围道（显式公式）形式重做对象层入口，Gamma 项单独算。

设定：
  h(u) 为 u=log x 上的函数，Fourier 对
     hhat(t) = ∫ h(u) e^{-i u t} du ,   h(u) = (1/2π) ∫ hhat(t) e^{i u t} dt
  待验恒等式（候选 A，Omega = 2 Re psi(1/4 + i r/2)）：
     Σ_ρ hhat(γ_ρ) = hhat(i/2) + hhat(-i/2)
                     - Σ_n Λ(n)/√n [ h(log n) + h(-log n) ]
                     - (1/2π) ∫ hhat(r) Omega(r) dr

第一阶段（校准）：取 a 大，使 hhat 在 γ_1=14.13 处已死（零点侧为 0），
  此时上式右端必须恒等于 0，据此判定 Gamma 项的归一化（系数取 1 还是 1/2 还是 2）。
第二阶段（验证）：取 a 小，zeros 进入，左右两端各自独立算出，比相对误差。
"""
import json
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 30

ZERO_FILE = '_probe_47_gammas.json'
with open(ZERO_FILE, 'r', encoding='utf-8') as f:
    raw = json.load(f)
gammas = [float(g) for g in raw]
gammas = [g for g in gammas if g > 0]
print('zeros loaded: %d, gamma_max = %.6f' % (len(gammas), max(gammas)))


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
        else:
            lam[n] = math.log(p)
    return lam


# hhat(t) = exp(-a t^2);  h(u) = (4πa)^{-1/2} exp(-u^2/(4a))
def hhat(t, a):
    return math.exp(-a * t * t)


def hfun(u, a):
    return math.exp(-u * u / (4.0 * a)) / math.sqrt(4.0 * math.pi * a)


def zero_sum(a):
    s = 0.0
    for g in gammas:
        s += hhat(g, a)
    return 2.0 * s


def pole_sum(a):
    return hhat(0.5j, a) + hhat(-0.5j, a)


def prime_sum(a, lam, nmax):
    s = 0.0
    for n in range(2, nmax + 1):
        if lam[n] != 0.0:
            u = math.log(n)
            s += lam[n] / math.sqrt(n) * (hfun(u, a) + hfun(-u, a))
    return s


def gamma_term(a, coef):
    """(coef/2π) ∫ hhat(r) * 2 Re psi(1/4 + i r/2) dr"""
    def integrand(r):
        r = mp.mpf(r)
        om = 2.0 * mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r))
        return mp.e ** (-a * r * r) * om
    val = mp.quad(integrand, [-mp.inf, mp.inf])
    return float(coef * val / (2 * mp.pi))


def run(a, coef_list=(0.5, 1.0, 2.0)):
    umax = math.sqrt(40.0 * a) + 1.0
    nmax = int(math.exp(umax)) + 2
    nmax = min(nmax, 3000000)
    lam = sieve_lambda(nmax)
    ps = pole_sum(a)
    pr = prime_sum(a, lam, nmax)
    zs = zero_sum(a)
    out = {'a': a, 'pole': ps, 'prime': pr, 'zero': zs}
    for c in coef_list:
        gt = gamma_term(a, c)
        out['arch_coef_%s' % c] = gt
        out['resid_coef_%s' % c] = zs - (ps - pr - gt)
    return out


print('\n=== 第一阶段：零点侧为 0，解出 Gamma 项应该等于多少 ===')
stage1 = []
for a in (0.30, 0.50, 0.80):
    r = run(a)
    need = r['pole'] - r['prime']
    print('a=%.2f  pole=%.10f  prime=%.10f  need(arch)=%.10f  zero=%.3e'
          % (a, r['pole'], r['prime'], need, r['zero']))
    for c in (0.5, 1.0, 2.0):
        gt = r['arch_coef_%s' % c]
        print('        coef=%.1f  arch=%14.10f   need/arch=%.6f'
              % (c, gt, need / gt if gt != 0 else float('nan')))
    r['need'] = need
    stage1.append(r)

print('\n=== 第二阶段：零点进入，独立比对两端 ===')
stage2 = []
for a in (0.020, 0.010, 0.005):
    r = run(a, coef_list=(1.0,))
    rhs = r['pole'] - r['prime'] - r['arch_coef_1.0']
    lhs = r['zero']
    rel = (lhs - rhs) / max(abs(lhs), 1e-300)
    r['lhs'] = lhs
    r['rhs'] = rhs
    r['rel'] = rel
    print('a=%.3f  LHS(zero)=%.10f  RHS=%.10f  abs=%.3e  rel=%.3e'
          % (a, lhs, rhs, lhs - rhs, rel))
    stage2.append(r)

json.dump({'stage1': stage1, 'stage2': stage2},
          open('_probe_49b_gamma.json', 'w', encoding='utf-8'),
          indent=1, ensure_ascii=False)
print('\nsaved _probe_49b_gamma.json')