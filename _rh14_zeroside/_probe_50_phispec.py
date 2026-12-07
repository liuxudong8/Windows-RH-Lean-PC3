# -*- coding: utf-8 -*-
"""50: 把 Φ 翻译成谱像——用素数侧生成零点梳。

Φ(w) = Σ_ρ e^{iγ_ρ w} 本身不能画（含 e^{±w/2} 指数爆发 + 发散的 δ 梳）。
可画的是它的谱像：取 ĥ(t) = e^{-(t-γ0)²/(2σ²)}（单峰、实、非负），
则  W(g) = Σ_ρ ĥ(γ_ρ) = Σ_k [e^{-(γ_k-γ0)²/2σ²} + e^{-(γ_k+γ0)²/2σ²}]
是一个"梳"，峰在 γ_k。而四点式给 W 的素数侧表达：

  W = ĥ(i/2)+ĥ(-i/2) - Σ_n Λ(n)/√n [h(log n)+h(-log n)] - (1/2π)∫ ĥ Ω
    = pole - prime - omega

其中 h(u) = (σ/√(2π)) e^{i u γ0} e^{-σ²u²/2}，故
  h(log n)+h(-log n) = 2(σ/√(2π)) cos(γ0 log n) e^{-σ² log²n / 2}

于是"扫 γ0 看四点式右端"= 从素数侧反推零点位置。这是恒等式，但方向反了：
零点从"输入"变成"输出"。若峰落在 γ_k 上，说明零点被素数完全编码。
"""
import json
import math

import numpy as np
import numpy.polynomial.hermite as npH
from scipy.special import digamma
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = r'C:\proj2\_rh14_zeroside'
sig = 0.30
WMAX = 12.0
NMAX = int(round(math.exp(WMAX)))
SQ2 = math.sqrt(2.0)
LOGPI = math.log(math.pi)
TWO_PI = 2.0 * math.pi

print('sigma = %.2f, log n <= %.1f, Nmax = %d' % (sig, WMAX, NMAX))

# ---------- 素数表与 Lambda ----------
def primes_upto(N):
    s = np.ones(N + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


P = primes_upto(NMAX)
lam = np.zeros(NMAX + 1)
for p in P:
    L = math.log(float(p))
    pk = int(p)
    while pk <= NMAX:
        lam[pk] = L          # 每个 p^k 唯一，直接赋值
        pk *= int(p)
print('primes: %d, nonzero Lambda: %d' % (len(P), int(np.count_nonzero(lam))))

n_all = np.arange(2, NMAX + 1)
lam_all = lam[2:]
keep = lam_all > 0
n_arr = n_all[keep].astype(float)
lam_arr = lam_all[keep]
logn = np.log(n_arr)
# w_n = (Λ(n)/√n) * 2*(σ/√(2π)) * e^{-σ² log²n / 2}
wgt = (lam_arr / np.sqrt(n_arr)) * (2.0 * sig / math.sqrt(TWO_PI)) * np.exp(-0.5 * sig * sig * logn * logn)
print('sum w_n = %.6f' % float(np.sum(np.abs(wgt))))

# ---------- Gamma 求积节点 (Gauss-Hermite, ∫e^{-x²}f dx) ----------
xs, ws = npH.hermgauss(28)

def omega_of(g0):
    t = g0 + sig * SQ2 * xs
    om = LOGPI - np.real(digamma(0.25 + 0.5j * t))
    return float(sig * SQ2 * np.sum(ws * om) / TWO_PI)

def pole_of(g0):
    # ĥ(i/2)+ĥ(-i/2) = 2 e^{-(γ0²-1/4)/(2σ²)} cos(γ0/(2σ²))
    return 2.0 * math.exp(-(g0 * g0 - 0.25) / (2.0 * sig * sig)) * math.cos(g0 / (2.0 * sig * sig))

# ---------- 扫描 ----------
g0s = np.arange(10.0, 40.0 + 1e-9, 0.02)
prime = np.zeros_like(g0s)
B = 150
for i in range(0, len(g0s), B):
    blk = g0s[i:i + B]
    C = np.cos(np.outer(blk, logn))
    prime[i:i + B] = C @ wgt
    print('  block %3d/%3d' % (i // B + 1, (len(g0s) + B - 1) // B), end='\r')
print()

pole = np.array([pole_of(x) for x in g0s])
omega = np.array([omega_of(x) for x in g0s])
R = pole - prime - omega

# ---------- 零点侧参考 ----------
gams = np.array([float(x) for x in json.load(
    open(OUT + r'\_probe_47_gammas.json', encoding='utf-8'))])
gk = gams[gams < 60.0]
ref = np.zeros_like(g0s)
for g in gk:
    ref += np.exp(-(g - g0s) ** 2 / (2 * sig * sig))
    ref += np.exp(-(g + g0s) ** 2 / (2 * sig * sig))

dev = R - ref
rel = np.abs(dev) / np.maximum(np.abs(ref), 1e-300)
print('\nzeros below 60: %s' % np.round(gk, 4).tolist())
print('max |R-ref| = %.3e   at gamma0 = %.2f' % (float(np.max(np.abs(dev))), float(g0s[int(np.argmax(np.abs(dev)))])))
print('max rel dev (ref>0.1) = %.3e' % float(np.max(rel[ref > 0.1])))
print('R at zeros: %s' % np.round(np.interp(gk, g0s, R), 6).tolist())
print('R at midpoints: %s' % np.round(np.interp((gk[:-1] + gk[1:]) / 2, g0s, R), 6).tolist())
print('pole max = %.3e' % float(np.max(np.abs(pole))))

# ---------- 图 ----------
fig, ax = plt.subplots(1, 2, figsize=(13.0, 4.6))

a0 = ax[0]
a0.plot(g0s, ref, color='crimson', lw=1.6, label=r'zero side  $\sum_k e^{-(\gamma_k-\gamma_0)^2/2\sigma^2}$')
a0.plot(g0s, R, color='navy', lw=1.0, ls='--', label='prime side  pole - prime - omega')
for g in gk:
    a0.axvline(g, color='0.6', lw=0.6, ls=':')
a0.set_xlabel(r'$\gamma_0$')
a0.set_ylabel('W')
a0.set_title(r'$\sigma=%.2f$: zeros generated from primes' % sig)
a0.legend(fontsize=9, loc='upper right')
a0.grid(alpha=0.25)

a1 = ax[1]
a1.plot(g0s, prime, color='darkgreen', lw=0.9, label='prime')
a1.plot(g0s, omega, color='darkorange', lw=0.9, label='omega')
a1.plot(g0s, R, color='navy', lw=0.8, label='R = pole - prime - omega')
a1.axhline(0.0, color='0.3', lw=0.6)
for g in gk:
    a1.axvline(g, color='0.6', lw=0.6, ls=':')
a1.set_xlabel(r'$\gamma_0$')
a1.set_ylabel('value')
a1.set_title('cancellation: neither term is the comb')
a1.legend(fontsize=9, loc='upper right')
a1.grid(alpha=0.25)

fig.tight_layout()
fig.savefig(OUT + r'\_probe_50_phispec.png', dpi=170)
print('\nsaved _probe_50_phispec.png')

json.dump(dict(sigma=sig, wmax=WMAX, nmax=NMAX,
               gamma0=g0s.tolist(), R=R.tolist(), ref=ref.tolist(),
               pole=pole.tolist(), prime=prime.tolist(), omega=omega.tolist(),
               zeros=gk.tolist(),
               max_abs_dev=float(np.max(np.abs(dev))),
               max_rel_dev=float(np.max(rel[ref > 0.1]))),
          open(OUT + r'\_probe_50_phispec.json', 'w', encoding='utf-8'),
          ensure_ascii=False)
print('saved _probe_50_phispec.json')