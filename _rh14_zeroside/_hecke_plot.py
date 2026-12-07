# -*- coding: utf-8 -*-
import json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SRC = r"C:\proj2\_rh14_zeroside\_hecke_theta.json"
OUT = r"C:\proj2\_rh14_zeroside\hecke_model.png"

d = json.load(open(SRC))
ths = np.array(d['theta'])
bins = d['bins']

fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.8))

# ---- A: GL(2) 43a1 ----
ax = axes[0]
w = math.pi / bins
counts, edges = np.histogram(ths, bins=bins, range=(0, math.pi))
dens = counts / (len(ths) * w)
centers = (edges[:-1] + edges[1:]) / 2
ax.bar(centers, dens, width=w * 0.9, color='#4a7ebb', alpha=0.78,
       edgecolor='none', label='43a1 empirical  (n = %d)' % len(ths))
x = np.linspace(0, math.pi, 500)
ax.plot(x, (2 / math.pi) * np.sin(x) ** 2, 'r-', lw=2.2, label='Sato-Tate   (2/pi) sin^2 theta')
ax.set_xlabel(r'$\theta_p=\arccos\left(a_p/2\sqrt{p}\right)$', fontsize=11)
ax.set_ylabel('density', fontsize=10)
ax.set_title('GL(2): continuous support [0, pi]   (19 of 20 bins occupied)', fontsize=10.5)
ax.set_xlim(0, math.pi)
ax.set_ylim(0, 0.95)
ax.legend(frameon=False, fontsize=9, loc='upper center')
ax.grid(alpha=0.22)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# ---- B: GL(1) 离散支撑 ----
ax = axes[1]
ax.axvspan(0, math.pi, color='#d9d9d9', alpha=0.5)
ax.text(math.pi / 2, 1.06, 'GL(2) support: the whole interval', ha='center',
        fontsize=9, color='#555555')
ax.vlines([0], 0, 1.0, colors='#c0392b', lw=3.0)
ax.text(0.13, 0.92, r'$\zeta(s)$:  $a_p\equiv 1$' + '\nsupport = {0}', fontsize=9.5, color='#c0392b')
ax.vlines([0, math.pi], 0, 0.52, colors='#2e8b57', lw=2.2, linestyles='dashed')
ax.text(math.pi - 0.05, 0.40, r'$L(s,\chi_{-3})$:  $a_p\in\{\pm1\}$' + '\nsupport = {0, pi}',
        fontsize=9.5, color='#2e8b57', ha='right')
ax.set_xlim(-0.3, math.pi + 0.3)
ax.set_ylim(0, 1.15)
ax.set_xlabel(r'$\theta$', fontsize=11)
ax.set_yticks([])
ax.set_title('GL(1): finite support, no continuous parameter', fontsize=10.5)
ax.grid(alpha=0.22, axis='x')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig(OUT, dpi=200, facecolor='white')
print('saved', OUT)
print('mean |a|/2sqrt(p) =', float(np.mean(np.abs(np.cos(ths)))), ' theory 4/(3pi) =', 4 / (3 * math.pi))