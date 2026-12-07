# -*- coding: utf-8 -*-
"""谱流成本阶：两联图"""
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

def Nzeros(T):
    return T / (2 * math.pi) * math.log(T / (2 * math.pi))

xs = [6 + 0.05 * i for i in range(int((24 - 6) / 0.05) + 1)]
Ts = [10 ** x for x in xs]

A = [Nzeros(T) * 2 * math.sqrt(T / (2 * math.pi)) for T in Ts]      # 扫描定位
B = [Nzeros(T) * math.log2(Nzeros(T)) ** 2 for T in Ts]             # 一次指标
BASE = [T for T in Ts]                                              # T^{1+o(1)} 下界

fig, ax = plt.subplots(1, 2, figsize=(12.4, 4.9))

ax[0].loglog(Ts, A, lw=2.0, label='扫描定位：N(T)·√T ~ T^{3/2}log T')
ax[0].loglog(Ts, B, lw=2.0, ls='--', label='一次指标：T·log²N（只给计数）')
ax[0].loglog(Ts, BASE, lw=1.4, ls=':', color='gray', label='T^{1+o(1)} 基准')
ax[0].axhline(1e21, color='crimson', lw=1.2, ls='-.', label='年算力上限 ~10^21 次')
ax[0].set_xlabel('log10 T（高度）')
ax[0].set_ylabel('操作数')
ax[0].set_title('成本阶：定位永远比计数贵一个 √T')
ax[0].grid(alpha=0.3, which='both')
ax[0].legend(fontsize=9, loc='upper left')

ratio = [a / b for a, b in zip(A, BASE)]
ax[1].semilogx(Ts, [math.log10(r) for r in ratio], lw=2.2, color='darkorange')
ax[1].axhline(0, color='gray', lw=1.0, ls=':')
ax[1].set_xlabel('高度 T')
ax[1].set_ylabel('log10（扫描 / 基准）')
ax[1].set_title('相对基准的恶化：10^6 起落后，10^15 差三个量级')
ax[1].grid(alpha=0.3, which='both')

for a in ax:
    a.set_xscale('log')
plt.tight_layout()
out = r'C:\proj2\_rh14_zeroside\spectral_flow_cost.png'
plt.savefig(out, dpi=170)
print('saved', out)
