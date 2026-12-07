# -*- coding: utf-8 -*-
"""50e: 出图——左：全窗谱像(sigma=0.6)；右：间距 1.77 那对的局部，
sigma=0.6(平台) vs sigma=0.4(分开)，直观看分辨率代价。"""
import json

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = r'C:\proj2\_rh14_zeroside'
d = json.load(open(OUT + r'\_probe_50_phispec.json', encoding='utf-8'))
g0 = np.array(d['gamma0'])
R6 = np.array(d['R'])
ref6 = np.array(d['ref'])
gk = np.array(d['zeros'])

arr = np.load(OUT + r'\_probe_50c_R.npy')
g4, R4, ref4 = arr[0], arr[1], arr[2]

ZA, ZB = 48.00515, 49.77383

fig, ax = plt.subplots(1, 2, figsize=(13.4, 4.6))

a0 = ax[0]
a0.plot(g0, ref6, color='crimson', lw=2.4, alpha=0.7,
        label=r'zeros: $\sum_k e^{-(\gamma_k-\gamma_0)^2/2\sigma^2}$')
a0.plot(g0, R6, color='navy', lw=0.9, ls='--',
        label=r'primes: pole $-$ prime $-$ $\omega$')
for g in gk:
    a0.axvline(g, color='0.7', lw=0.5, ls=':')
a0.set_xlabel(r'$\gamma_0$')
a0.set_ylabel('W')
a0.set_title(r'21 zeros regenerated from 6139 prime powers ($\sigma=0.6$, $N=e^{11}$)')
a0.legend(fontsize=8.3, loc='upper right', framealpha=0.92)
a0.set_ylim(-0.06, 1.13)
a0.grid(alpha=0.2)

a1 = ax[1]
m = (g0 > 47.3) & (g0 < 50.5)
a1.plot(g0[m], R6[m], color='0.45', lw=1.6, label=r'$\sigma=0.6,\ N=e^{11}$ (platform)')
a1.plot(g4, R4, color='navy', lw=1.6, label=r'$\sigma=0.4,\ N=e^{16}$ (resolved)')
for z in (ZA, ZB):
    a1.axvline(z, color='crimson', lw=0.9, ls='--')
a1.annotate(r'$\gamma=48.005$', (ZA, 0.45), rotation=90, fontsize=8, ha='right', va='center')
a1.annotate(r'$\gamma=49.774$', (ZB, 0.45), rotation=90, fontsize=8, ha='left', va='center')
a1.set_xlabel(r'$\gamma_0$')
a1.set_ylabel('W')
a1.set_title(r'the 1.77 gap: resolution costs $N$: $e^{11}\to e^{16}$')
a1.legend(fontsize=8.3, loc='upper center', framealpha=0.92)
a1.set_ylim(-0.05, 1.15)
a1.grid(alpha=0.2)

fig.tight_layout()
fig.savefig(OUT + r'\_probe_50_final.png', dpi=170)
print('saved _probe_50_final.png')