# -*- coding: utf-8 -*-
"""52e: 出图——p_j 的两种算法（Taylor vs 500 零点），双对数。"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

j = list(range(1, 9))
pt = [2.3104993115419e-2, 3.717259928527e-5, 1.4417393140097e-7, 6.6303168025299e-10,
      3.2136641506166e-12, 1.587693451491e-14, 7.9033257240467e-17, 3.9464713999988e-19]
pz = [2.1956204025e-2, 3.7172084683e-5, 1.4417393094e-7, 6.6303168025e-10,
      3.2136641506e-12, 1.5876934515e-14, 7.9033257240e-17, 3.9464714000e-19]

fig, ax = plt.subplots(figsize=(7.2, 4.4))
ax.semilogy(j, pt, 'o-', color='navy', ms=7, lw=1.6, label=r'from $\zeta$ Taylor ($s=1/2$)')
ax.semilogy(j, pz, 'x', color='firebrick', ms=9, mew=1.8, label='from 500 zeros')
ax.annotate('truncation only:\n' + r'$4.97\%$', (1, pt[0]), xytext=(2.0, 1.5e-3),
            fontsize=9, arrowprops=dict(arrowstyle='->', lw=0.9, color='0.4'))
ax.set_xlabel(r'$j$')
ax.set_ylabel(r'$p_j=\sum_k \gamma_k^{-2j}$')
ax.set_title('power sums: Taylor coefficients vs zeros')
ax.legend(fontsize=9, loc='upper right')
ax.grid(alpha=0.25, which='both')
ax.set_xticks(j)
fig.tight_layout()
fig.savefig(r'C:\proj2\_rh14_zeroside\_probe_52_pj.png', dpi=170)
print('saved')