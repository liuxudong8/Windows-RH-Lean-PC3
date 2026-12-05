# -*- coding: utf-8 -*-
"""
45 号 §6 的探针：+1 系数能否被避开？
(1) 复现源稿 q=3, d=23, N=16, t=[1] 的表，核 (II.19)(II.20)(II.24) 的数值
(2) 穷举 2x2 群上 16 个支撑，算平凡特征系数 a_1
(3) 由支撑条件反推四特征系数，验证是否恒等于 (1, +1, -1, -1)
"""
import json
import math
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUTDIR = Path(r'C:\proj2\_rh14_zeroside')
LOG = []
def say(s):
    LOG.append(s)
    print(s)

# ---------- 0. 基本数据 ----------
NMAX = 200000

def sieve_lambda(n):
    """返回 lam[1..n]，Lambda 函数值；以及 spf"""
    spf = np.zeros(n + 1, dtype=np.int32)
    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    lam = np.zeros(n + 1, dtype=np.float64)
    for m in range(2, n + 1):
        p = spf[m]
        q, h = m, 0
        while q % p == 0:
            q //= p
            h += 1
        if q == 1:
            lam[m] = math.log(p)
    return lam, spf

lam, spf = sieve_lambda(NMAX)
say('[0] sieve done, Lambda(8)=%.6f Lambda(12)=%.6f' % (lam[8], lam[12]))

# 字符
def chi3(n):
    if n % 3 == 0:
        return 0
    return 1 if n % 3 == 1 else -1

LEG23 = {}
for a in range(23):
    if a == 0:
        LEG23[a] = 0
    else:
        r = pow(a, 11, 23)
        LEG23[a] = 1 if r == 1 else -1

def chi23(n):
    return LEG23[n % 23]

def chi69(n):
    return chi3(n) * chi23(n)

# ---------- 1. 复现源稿的表 ----------
# 列：r mod 16 归入 [1],[3],[5],[7] 之一（成对 ±r）
PAIR = {}
for s in ((1, 15), (3, 13), (5, 11), (7, 9)):
    for x in s:
        PAIR[x] = s
COLNAME = {(1, 15): '[1]', (3, 13): '[3]', (5, 11): '[5]', (7, 9): '[7]'}

cells = {}
for m in range(3, NMAX + 1, 2):          # 奇素数幂，跳过 2
    if lam[m] == 0:
        continue
    p = int(spf[m])
    if p == 3:                            # q 被省略
        continue
    v = 1 if chi3(m) == 1 else 0
    s = PAIR[m % 16]
    key = (v, s)
    c = (1 - chi23(m)) * math.log(p)
    cells.setdefault(key, []).append((m, c))

def S(key, y):
    return sum(c * max(y / m - 1.0, 0.0) for m, c in cells.get(key, []))

keys = [(v, s) for v in (0, 1) for s in ((1, 15), (3, 13), (5, 11), (7, 9))]
say('[1] 表：cell (v,[s]) 的 S(1000) / S(200000)，对照源稿 (II.19)')
paper19 = {
    (0, (1, 15)): (523.602, 230456.699), (0, (3, 13)): (224.352, 178879.838),
    (0, (5, 11)): (1441.249, 418604.451), (0, (7, 9)): (417.613, 224057.714),
    (1, (1, 15)): (291.947, 190566.123), (1, (3, 13)): (694.308, 264017.194),
    (1, (5, 11)): (578.281, 250761.014), (1, (7, 9)): (737.266, 284065.998),
}
Svals = {}
maxdev = 0.0
for k in keys:
    s0, s1 = S(k, 1000), S(k, NMAX)
    Svals[k] = (s0, s1)
    p0, p1 = paper19[k]
    d0, d1 = abs(s0 - p0), abs(s1 - p1)
    maxdev = max(maxdev, d0, d1)
    say('    v=%d %s   S(1e3)=%10.3f (paper %10.3f)  S(2e5)=%12.3f (paper %12.3f)'
        % (k[0], COLNAME[k[1]], s0, p0, s1, p1))
say('    最大偏差 = %.3f' % maxdev)

# P 与 M
a = 10000.0
gamma = 0.5772156649015329
cchi23 = -0.422120948038
logs_w = math.log(10.0) + 7 * math.log(0.05)
M = a * math.log(a) - a * (1 + gamma - cchi23) - a * (logs_w / 8.0)
say('[2] M = %.4f   （源稿 95444.4636）' % M)
say('    M 的读法须带系数 a：M = a log a − a(1+γ−c_χd) − a⟨log w⟩；')
say('    txt 的 (4.2)(II.14) 把三处 a 丢了，按 (5.1)(5.2) 推回的才是这个式子。')

excess = {}
for u in ((1, 15), (3, 13), (5, 11), (7, 9)):
    P = 10.0 * Svals[(1, u)][0] + 0.05 * sum(Svals[k][1] for k in keys if k != (1, u))
    excess[u] = P - M
    say('    u=%s  P=%.4f  P−M=%9.4f' % (COLNAME[u], P, P - M))
mean_ex = sum(excess.values()) / 4.0
say('    四份 excess = %.4f %.4f %.4f %.4f，均值 = %.4f（源稿 12.8631）'
    % (excess[(1, 15)], excess[(3, 13)], excess[(5, 11)], excess[(7, 9)], mean_ex))

# (I.29) 的算术：用源稿 (II.24) 的数
G24 = {1000: (1.531, 1.040, 1.332, -5.704), 1000000: (11.040, -16.153, -97.818, -657.145)}
say('[3] (I.29) 的算术复核（源稿 II.24 的数）：')
for y, (g, gq, gd, gqd) in G24.items():
    R = g + gq - gd - gqd
    say('    y=%d: G=%.3f G_q=%.3f G_d=%.3f G_qd=%.3f  ⇒ R=%.3f' % (y, g, gq, gd, gqd, R))
say('    源稿 R：6.944 (y=1e3)，749.850 (y=1e6) → 一致（末位来自四舍五入）')
say('    若 G 的系数取 0 而非 +1：y=1e3 得 5.412，y=1e6 得 738.810 —— 这就是“把 ζ 挖掉”的代价')

# ---------- 2. 16 个支撑的平凡特征系数 ----------
grp = [(1, 1), (1, -1), (-1, 1), (-1, -1)]      # (χ_q, χ_d) 的取值
def coeffs(w):
    c1 = sum(w) / 4.0
    cq = sum(w[i] * grp[i][0] for i in range(4)) / 4.0
    cd = sum(w[i] * grp[i][1] for i in range(4)) / 4.0
    cqd = sum(w[i] * grp[i][0] * grp[i][1] for i in range(4)) / 4.0
    return c1, cq, cd, cqd

say('[4] 穷举 2x2 群上 16 个支撑 S，算平凡特征系数 a_1：')
rows = []
for mask in range(16):
    w = [1.0 if (mask >> i) & 1 else 0.0 for i in range(4)]
    c1, cq, cd, cqd = coeffs(w)
    rows.append((mask, sum(w), c1, cq, cd, cqd))
for mask, sz, c1, cq, cd, cqd in rows:
    say('    S=%2d  |S|=%d  (a_1,a_q,a_d,a_qd)=(% .3f,% .3f,% .3f,% .3f)'
        % (mask, int(sz), c1, cq, cd, cqd))
nz = [r for r in rows if abs(r[2]) > 1e-12]
say('    a_1 ≠ 0 的支撑数：%d / 16；a_1 = 0 的只有 S=∅' % len(nz))

# 源稿用的支撑：唯一点 (χ_q=1, χ_d=−1)
w_paper = [1.0 if (g == (1, -1)) else 0.0 for g in grp]
c1, cq, cd, cqd = coeffs(w_paper)
ratio = [c1 / c1, cq / c1, cd / c1, cqd / c1]
say('[5] 源稿支撑（单点 χ_q=1, χ_d=−1）的系数：')
say('    (a_1,a_q,a_d,a_qd) = (% .4f,% .4f,% .4f,% .4f)' % (c1, cq, cd, cqd))
say('    归一化后 = (% .3f,% .3f,% .3f,% .3f)  → 恰为 1 + χ_q − χ_d − χ_qχ_d'
    % tuple(ratio))
say('    即 (I.29) 的系数不是展开式的选择，是支撑条件的唯一解。')

# ---------- 3. 图 ----------
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

sizes = [int(r[1]) for r in rows]
a1s = [r[2] for r in rows]
ax[0].bar(range(16), a1s, color='#4C72B0')
ax[0].set_xticks(range(16))
ax[0].set_xticklabels([str(r[0]) for r in rows], fontsize=7)
ax[0].set_xlabel('support index (bitmask of the 4 classes)')
ax[0].set_ylabel('$a_1$  (coefficient of the trivial character)')
ax[0].set_title('Exhaustive: $a_1=|S|/4$, zero only for $S=\\varnothing$')
ax[0].axhline(0, color='k', lw=0.8)
ax[0].annotate('$a_1=0$ only here', xy=(0, 0), xytext=(1.2, 0.06),
               arrowprops=dict(arrowstyle='->', lw=0.8), fontsize=8)

ys = [1000, 1000000]
labels = ['$G$ (+1)', '$G_{\\chi_q}$ (+1)', '$G_{\\chi_d}$ (−1)', '$G_{\\chi_q\\chi_d}$ (−1)']
xpos = np.arange(4)
width = 0.38
for k, y in enumerate(ys):
    v = G24[y]
    ax[1].bar(xpos + (k - 0.5) * width, v, width, label='y = %d' % y,
              color=('#4C72B0' if k == 0 else '#DD8452'))
ax[1].axhline(0, color='k', lw=0.8)
ax[1].set_xticks(xpos)
ax[1].set_xticklabels(labels, fontsize=8)
ax[1].set_ylabel('value')
ax[1].set_yscale('symlog', linthresh=1)
ax[1].legend(fontsize=8)
ax[1].set_title('$R_{q,d}=G+G_{\\chi_q}-G_{\\chi_d}-G_{\\chi_q\\chi_d}$  (paper, II.24)')

plt.tight_layout()
png = OUTDIR / '_probe_46_coeff.png'
plt.savefig(png, dpi=150)
say('[6] 图已存 %s' % png)

js = OUTDIR / '_probe_46_coeff.json'
with open(js, 'w', encoding='utf-8') as f:
    json.dump({
        'maxdev_S': maxdev,
        'M': M,
        'excess': {COLNAME[k]: float(v) for k, v in excess.items()},
        'mean_excess': mean_ex,
        'S_table': {str(k): [float(v[0]), float(v[1])] for k, v in Svals.items()},
        'supports': [{'mask': r[0], 'size': r[1], 'a1': r[2], 'aq': r[3],
                      'ad': r[4], 'aqd': r[5]} for r in rows],
        'paper_support_coeffs': [c1, cq, cd, cqd],
    }, f, ensure_ascii=False, indent=1)
say('[7] JSON 已存 %s' % js)

with open(OUTDIR / '_probe_46_coeff.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(LOG))
print('done')