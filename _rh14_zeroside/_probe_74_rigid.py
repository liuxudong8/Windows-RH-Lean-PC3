# -*- coding: utf-8 -*-
"""74：零点间距的刚性检验——固定阶 ODE 的解，其零点间距必须趋于常数"""
import json
import numpy as np

with open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    g = np.array([float(s) for s in json.load(f)])

d = np.diff(g)
print('zeros: %d, spacing samples: %d' % (len(g), len(d)))
print('spacing: mean=%.6f  std=%.6f  CV=%.6f' % (d.mean(), d.std(), d.std() / d.mean()))
print('min=%.6f  max=%.6f  max/min=%.3f' % (d.min(), d.max(), d.max() / d.min()))

# 分窗：若存在某个"局部周期"，CV 会随窗口增大收敛到 0
print('\nwindowed CV (window = 50):')
for i in range(0, len(d) - 50, 50):
    w = d[i:i + 50]
    print('  gamma in [%7.2f, %7.2f]  mean=%.4f  CV=%.4f' % (g[i], g[i + 50], w.mean(), w.std() / w.mean()))

# 归一化间距（GUE / Wigner surmise 的标准尺度）
s = d / d.mean()
print('\nnormalized spacing s = d/<d>:')
print('  mean=%.6f  var=%.6f  (Poisson var=1, GUE Wigner var~0.178)' % (s.mean(), s.var()))

# 拟合：若间距 ~ a + b*log(gamma)，看斜率是否与 2*pi/log(g/2pi) 一致
mask = g[:-1] > 20
x = np.log(g[:-1][mask] / (2 * np.pi))
y = d[mask]
A = np.vstack([np.ones_like(x), x]).T
coef, res, *_ = np.linalg.lstsq(A, y, rcond=None)
pred = A @ coef
print('\nfit d_k = a + b*log(g/2pi): a=%.5f b=%.5f' % (coef[0], coef[1]))
print('  theoretical b for N(T)~T/(2pi)log(T/2pi): b ~ 1.0 in units of 2pi/log^2 ... ')
R2 = 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)
print('  R^2 (smooth trend explains variance) = %.4f' % R2)
print('  residual CV after removing smooth trend = %.4f' % (np.std(y - pred) / np.mean(y)))

# 对照：2 阶 ODE 型间距（Bessel 零点型，间距 -> 常数 pi）
print('\ncontrol (Bessel J0 zeros, spacing -> pi = 3.14159):')
from scipy.special import jn_zeros
z = jn_zeros(0, 400)
dd = np.diff(z)
print('  mean=%.5f  CV=%.6f  max/min=%.4f' % (dd.mean(), dd.std() / dd.mean(), dd.max() / dd.min()))