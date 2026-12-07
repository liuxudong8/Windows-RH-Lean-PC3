# -*- coding: utf-8 -*-
"""51e: 出图——Newton margin vs m，三个 Cauchy 半径对比。"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# 实测值（_probe_51d_prec.py 输出）
m = list(range(1, 19))
r040 = [0.149688, 0.094115, 0.072404, 0.060063, 0.051855, 0.045903, 0.041342, 0.037712,
        0.034729, 0.030984, -0.115238, -1.020375, -0.933289, -0.113659, -0.066938,
        -0.062501, -0.058824, -0.055556]
r045 = [0.149688, 0.094115, 0.072404, 0.060063, 0.051852, 0.045727, 0.027981, -0.550082,
        -1.068162, -0.573909, -0.099606, -0.083406, -0.076923, -0.071428, -0.066667,
        -0.062500, -0.058824, -0.055556]
r035 = [0.149688, 0.094115, 0.072404, 0.060063, 0.051855, 0.045903, 0.041342, 0.037712,
        0.034739, 0.032253, 0.030135, 0.028308, 0.026711, 0.025302, 0.024049,
        0.022925, 0.021911, 0.020991]

fig, ax = plt.subplots(figsize=(7.6, 4.5))
ax.plot(m, r035, 'o-', color='navy', lw=1.8, ms=5, label=r'$r=0.35$  (converged)')
ax.plot(m, r040, 's--', color='darkorange', lw=1.5, ms=5, label=r'$r=0.40$')
ax.plot(m, r045, '^:', color='firebrick', lw=1.5, ms=5, label=r'$r=0.45$  (too close to pole)')
ax.axhline(0.0, color='k', lw=0.8)
ax.axvline(11, color='0.6', lw=0.7, ls='--')
ax.annotate('precision wall', (11.2, 0.10), fontsize=9, color='0.35')
ax.set_xlabel(r'$m$')
ax.set_ylabel(r'$\tilde a_m^2/(\tilde a_{m-1}\tilde a_{m+1})-(m+1)/m$')
ax.set_title('Newton margin: violation is a quadrature artefact')
ax.legend(fontsize=9)
ax.grid(alpha=0.25)
ax.set_ylim(-0.7, 0.20)
fig.tight_layout()
fig.savefig(r'C:\proj2\_rh14_zeroside\_probe_51_newton.png', dpi=170)
print('saved')