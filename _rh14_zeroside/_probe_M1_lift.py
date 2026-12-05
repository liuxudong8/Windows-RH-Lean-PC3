# -*- coding: utf-8 -*-
"""39 号配图 v2：改用 Ranks 全约束可行的 (k,m,t,ord)=(8,4,17,3)。
左：nu(i) 在 i>=k 段是平块（块宽 t+1=18）；右：块高每步降 (t+1)-Delta e <= -2。"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json
from fractions import Fraction as F

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

k, m, t = 8, 4, 17
def N(j): return k + j * (t + 1)

u = [F(55, 2), F(45, 2), F(35, 2), F(25, 2), F(15, 2), F(5, 2), F(-5, 2), F(-15, 2)]
v = [F(25), F(20), F(15), F(10), F(5), F(0), F(-5)]
b = [F(8), F(28), F(48), F(68)]
e = [F(18), F(38), F(58), F(78)]
w = F(100)

def srcPar(i):
    if i < k:
        if 1 <= i and i + 1 < k:
            return v[i - 1] - F(1, 2)
        return u[i]
    ell = (i - k) // (t + 1)
    if ell >= m:
        return F(0)
    r = (i - k) % (t + 1) + 1
    return -e[ell] + F(t + 2 - 2 * r, 2)

def nu(j, i):
    return srcPar(i) + w - F(N(j - 1) + N(j) - 1 - 2 * i, 2)

j = 3
n = N(j - 1)
idx = list(range(n))
ys = [float(nu(j, i)) for i in idx]
# 去掉 sigma 的版本：只把 r 项加回去
ys_nosig = []
for i in idx:
    if i < k:
        ys_nosig.append(ys[i])
    else:
        r = (i - k) % (t + 1) + 1
        ys_nosig.append(ys[i] + r - 1)

levels, preds = [], []
for ell in range(m):
    lo = k + ell * (t + 1)
    P = float(-e[ell] + w - F(N(j - 1) + N(j), 2) + k + F(t + 3, 2) + ell * (t + 1) - 1)
    preds.append(P)
    if lo + t + 1 <= n:
        levels.append(float(nu(j, lo)))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6))

for ell in range(len(preds)):
    lo = k + ell * (t + 1)
    if lo > n:
        break
    ax1.axvspan(lo - 0.5, min(lo + t + 0.5, n - 0.4),
                color='#EDEDED' if ell % 2 == 0 else '#F7F7F7', zorder=0)
ax1.step(idx, ys, where='mid', color='#B22222', lw=2.2, label='nu(i)：Lean 的平块')
ax1.plot(idx[k:], ys_nosig[k:], color='#4A6FA5', lw=1.3, ls='--',
         label='去掉 sigma(r)：斜率 +1 的斜塔')
ax1.axvline(k - 0.5, color='k', lw=0.9, ls=':')
ax1.text(k + 0.3, min(ys) + 1.2, 'i = k', fontsize=9)
ax1.set_xlabel('列编号 i（0 基）')
ax1.set_ylabel('核度数 nu(i)')
ax1.set_title('左：%d 列 = 前 k 列 + %d 个平块（块宽 t+1 = %d）' % (n, len(levels), t + 1), fontsize=11)
ax1.legend(fontsize=9, loc='center right')

obs = list(range(len(levels)))
ax2.plot(obs, levels, 'o-', color='#B22222', lw=2, label='实测块高')
for ell, L in enumerate(levels):
    ax2.annotate('%d' % L, (ell, L), textcoords='offset points', xytext=(7, 6), fontsize=9)
if len(preds) > len(levels):
    ext_x = list(range(len(levels) - 1, len(preds)))
    ext_y = preds[len(levels) - 1:]
    ax2.plot(ext_x, ext_y, 's--', color='#4A6FA5', lw=1.3, ms=5, label='外推（需 j>3，受 j<=m 限制）')
ax2.set_xlabel('块号 ell')
ax2.set_ylabel('块高')
ax2.set_title('右：块高每步降 (t+1) - Δe = %d - %d = %d' % (t + 1, int(e[1] - e[0]), (t + 1) - int(e[1] - e[0])),
             fontsize=11)
ax2.legend(fontsize=9, loc='upper right')
ax2.set_xticks(range(len(preds)))
ax2.grid(alpha=0.3)

fig.tight_layout()
PNG = r'C:\proj2\_rh14_zeroside\_probe_M1_lift.png'
fig.savefig(PNG, dpi=180)

out = {
    'params': {'k': k, 'm': m, 't': t, 'j': j, 'w': int(w), 'ord': 3},
    'n_cols': n,
    'nu_head': ys[:k],
    'block_levels_observed': levels,
    'block_levels_predicted': preds,
    'e_gaps': [int(e[i + 1] - e[i]) for i in range(m - 1)],
}
json.dump(out, open(r'C:\proj2\_rh14_zeroside\_probe_M1_lift.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('saved', PNG)
print(json.dumps(out, ensure_ascii=False, indent=2))