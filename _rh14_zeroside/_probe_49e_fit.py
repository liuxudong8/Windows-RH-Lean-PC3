# -*- coding: utf-8 -*-
"""49e: 用 26 个 a 点拟合 arch 泛函的两个基，检查残差量级。
基：
  B1(a) = (1/2π) ∫ e^{-a r²} Re psi(1/4+i r/2) dr
  B2(a) = (1/2π) ∫ e^{-a r²} dr = sqrt(pi/a)/(2π)
若 A(a) = c1 B1 + c2 B2 拟合残差很小，则 form 确定；再读 c1,c2 的识别值。
"""
import json
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 25

rows = json.load(open('_probe_49d.json', encoding='utf-8'))['data']
A_vals = np.array([r[1] for r in rows])
a_vals = np.array([r[0] for r in rows])


def B1(a):
    f = lambda r: mp.e ** (-a * r * r) * mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r))
    return float(mp.quad(f, [-mp.inf, mp.inf]) / (2 * mp.pi))


B1v = np.array([B1(a) for a in a_vals])
B2v = np.array([math.sqrt(math.pi / a) / (2 * math.pi) for a in a_vals])

X = np.column_stack([B1v, B2v])
coef, *_ = np.linalg.lstsq(X, A_vals, rcond=None)
pred = X @ coef
rel = np.linalg.norm(pred - A_vals) / np.linalg.norm(A_vals)
print('c1 = %.6f   c2 = %.6f   (c2/log pi = %.6f)   relres = %.3e'
      % (coef[0], coef[1], coef[1] / math.log(math.pi), rel))
print()
print('   a        A_meas      A_fit       diff')
for a, am, af in zip(a_vals, A_vals, pred):
    print('  %.5f  %10.6f  %10.6f  %10.2e' % (a, am, af, am - af))

# 单基拟合，看是否 c1 单独就够
c1s = float(np.dot(B1v, A_vals) / np.dot(B1v, B1v))
r1 = np.linalg.norm(c1s * B1v - A_vals) / np.linalg.norm(A_vals)
print('\n只用 B1：c1 = %.6f, relres = %.3e' % (c1s, r1))

c2s = float(np.dot(B2v, A_vals) / np.dot(B2v, B2v))
r2 = np.linalg.norm(c2s * B2v - A_vals) / np.linalg.norm(A_vals)
print('只用 B2：c2 = %.6f, relres = %.3e' % (c2s, r2))