# -*- coding: utf-8 -*-
"""50b: 谱像 v2——sigma = 0.6，把截断压到 1e-9。

取 ĥ(t) = e^{-(t-γ0)²/(2σ²)}，W = Σ_ρ ĥ(γ_ρ) 是零点梳。
四点式给 W = pole - prime - omega，全部可算，扫 γ0 即"从素数反推零点"。
σ = 0.6：h 宽 1/σ ≈ 1.7，log n 到 11 时 e^{-σ²log²n/2} = 3.4e-10，截断可忽略；
而 σ = 0.6 << 零点间距 6.9/3，峰不重叠。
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
sig = 0.60
WMAX = 11.0
NMAX = int(round(math.exp(WMAX)))
SQ2 = math.sqrt(2.0)
LOGPI = math.log(math.pi)
TWO_PI = 2.0 * math.pi
G0MIN, G0MAX, STEP = 10.0, 80.0, 0.01

print('sigma = %.2f, log n <= %.1f, Nmax = %d' % (sig, WMAX, NMAX))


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
        lam[pk] = L
        pk *= int(p)

n_all = np.arange(2, NMAX + 1)
lam_all = lam[2:]
keep = lam_all > 0
n_arr = n_all[keep].astype(float)
logn = np.log(n_arr)
wgt = (lam_all[keep] / np.sqrt(n_arr)) * (2.0 * sig / math.sqrt(TWO_PI)) * np.exp(-0.5 * sig * sig * logn * logn)
print('prime powers: %d, sum|w| = %.6f, w at log n=%.0f: %.2e'
      % (len(n_arr), float(np.sum(np.abs(wgt))), logn[-1], float(np.abs(wgt[-1]))))

xs, ws = npH.hermgauss(40)


def omega_of(g0):
    t = g0 + sig * SQ2 * xs
    return float(sig * SQ2 * np.sum(ws * (LOGPI - np.real(digamma(0.25 + 0.5j * t)))) / TWO_PI)


def pole_of(g0):
    return 2.0 * math.exp(-(g0 * g0 - 0.25) / (2.0 * sig * sig)) * math.cos(g0 / (2.0 * sig * sig))


g0s = np.arange(G0MIN, G0MAX + 1e-9, STEP)
prime = np.zeros_like(g0s)
B = 250
for i in range(0, len(g0s), B):
    blk = g0s[i:i + B]
    prime[i:i + B] = np.cos(np.outer(blk, logn)) @ wgt
pole = np.array([pole_of(x) for x in g0s])
omega = np.array([omega_of(x) for x in g0s])
R = pole - prime - omega

gams = np.array([float(x) for x in json.load(
    open(OUT + r'\_probe_47_gammas.json', encoding='utf-8'))])
gk = gams[(gams > G0MIN) & (gams < G0MAX)]
ref = np.zeros_like(g0s)
for g in gk:
    ref += np.exp(-(g - g0s) ** 2 / (2 * sig * sig))
    ref += np.exp(-(g + g0s) ** 2 / (2 * sig * sig))

dev = R - ref
mref = ref > 0.2
print('\nzeros in window: %d' % len(gk))
print('max |R-ref|          = %.3e' % float(np.max(np.abs(dev))))
print('max rel dev (ref>0.2)= %.3e' % float(np.max(np.abs(dev[mref]) / ref[mref])))
print('pole max             = %.3e' % float(np.max(np.abs(pole))))

# 每个零点的局部极大与峰位偏差
from scipy.signal import find_peaks
pk, _ = find_peaks(R, height=0.5)
print('\npeak positions (R) vs zeros:')
for i in range(min(len(pk), len(gk))):
    print('  %2d  R-peak = %10.5f   zero = %10.5f   shift = %+8.5f   R = %.8f'
          % (i + 1, g0s[pk[i]], gk[i], g0s[pk[i]] - gk[i], R[pk[i]]))

fig, ax = plt.subplots(1, 2, figsize=(13.2, 4.7))
a0 = ax[0]
a0.plot(g0s, ref, color='crimson', lw=2.2, alpha=0.75,
        label=r'zeros: $\sum_k e^{-(\gamma_k-\gamma_0)^2/2\sigma^2}$')
a0.plot(g0s, R, color='navy', lw=0.9, ls='--',
        label=r'primes: pole $-$ prime $-$ $\omega$')
for g in gk:
    a0.axvline(g, color='0.65', lw=0.5, ls=':')
a0.set_xlabel(r'$\gamma_0$')
a0.set_ylabel('W')
a0.set_title(r'zeros regenerated from primes  ($\sigma=%.1f$)' % sig)
a0.legend(fontsize=8.5, loc='upper right', framealpha=0.9)
a0.grid(alpha=0.22)

a1 = ax[1]
a1.plot(g0s, prime, color='darkgreen', lw=0.8, label='prime term')
a1.plot(g0s, omega, color='darkorange', lw=0.8, label=r'$\omega$ term')
a1.plot(g0s, R, color='navy', lw=0.8, label=r'$R=$ pole $-$ prime $-$ $\omega$')
a1.axhline(0.0, color='0.35', lw=0.6)
a1.set_xlabel(r'$\gamma_0$')
a1.set_ylabel('value')
a1.set_title('cancellation: neither term is the comb')
a1.legend(fontsize=8.5, loc='upper right', framealpha=0.9)
a1.grid(alpha=0.22)
fig.tight_layout()
fig.savefig(OUT + r'\_probe_50_phispec.png', dpi=170)
print('\nsaved _probe_50_phispec.png')

json.dump(dict(sigma=sig, wmax=WMAX, nmax=NMAX, step=STEP,
               gamma0=g0s.tolist(), R=R.tolist(), ref=ref.tolist(),
               pole=pole.tolist(), prime=prime.tolist(), omega=omega.tolist(),
               zeros=gk.tolist(),
               peaks=g0s[pk].tolist(), peak_R=R[pk].tolist(),
               max_abs_dev=float(np.max(np.abs(dev))),
               max_rel_dev=float(np.max(np.abs(dev[mref]) / ref[mref]))),
          open(OUT + r'\_probe_50_phispec.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('saved _probe_50_phispec.json')