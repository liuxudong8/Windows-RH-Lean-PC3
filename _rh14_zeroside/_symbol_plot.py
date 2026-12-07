# -*- coding: utf-8 -*-
"""符号显式性验证图：平滑相位贴住阶梯；间距涨落"""
import mpmath as mp
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False
mp.mp.dps = 25

# 前 100 个零点
zeros = [float(mp.im(mp.zetazero(n))) for n in range(1, 101)]
Tmax = 500.0
ts = np.linspace(14.0, Tmax, 900)
theta = np.array([float(mp.siegeltheta(t) / mp.pi + 1) for t in ts])

fig, ax = plt.subplots(1, 2, figsize=(12.4, 4.9))

ax[0].plot(ts, theta, lw=2.0, color='steelblue', label=r'$\theta(t)/\pi+1$（平滑）')
steps = [z for z in zeros if z <= Tmax]
ax[0].step(steps, np.arange(1, len(steps) + 1), where='post', lw=1.4,
           color='crimson', label=r'$N(t)$（阶梯）')
ax[0].set_xlabel('t')
ax[0].set_ylabel('计数')
ax[0].set_title('符号的平滑部分贴住零点阶梯：偏差 S(t) 恒小于 1')
ax[0].legend(fontsize=10, loc='upper left')
ax[0].grid(alpha=0.3)

ns = list(range(10, 100, 2))
gaps, preds = [], []
for n in ns:
    g1 = zeros[n - 1]
    g2 = zeros[n]
    gaps.append(g2 - g1)
    preds.append(float(mp.pi / mp.log(g1 / (2 * mp.pi))))
ratio = np.array(gaps) / np.array(preds)
ax[1].scatter(ns, ratio, s=26, color='darkorange', zorder=3)
ax[1].axhline(1.0, color='gray', lw=1.2, ls='--', label='平均间距 d = pi/log(t/2pi)')
ax[1].axhline(2.0, color='crimson', lw=1.2, ls=':', label='准周期 L = 2d')
ax[1].set_xlabel('零点序号 n')
ax[1].set_ylabel('间距 / 平均间距')
ax[1].set_title('单点间距在 GUE 涨落内摆动，均值贴住 d')
ax[1].legend(fontsize=9, loc='upper right')
ax[1].grid(alpha=0.3)

plt.tight_layout()
out = r'C:\proj2\_rh14_zeroside\symbol_explicit.png'
plt.savefig(out, dpi=170)
print('saved', out)
print('S 最大偏差', max(abs(float(mp.im(mp.zetazero(n)) * 0))) if False else '')
ss = []
for n in range(1, 101):
    g = float(mp.im(mp.zetazero(n)))
    ss.append(n - (float(mp.siegeltheta(g)) / np.pi + 1))
print('S(t) 范围: %.4f .. %.4f, 均值 %.4f' % (min(ss), max(ss), sum(ss) / len(ss)))