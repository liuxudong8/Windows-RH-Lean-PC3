# -*- coding: utf-8 -*-
"""49j: 用多组候选基拟合 Omega，看哪组能把 26 个 A(a) 压到 1e-9。
A(a) = (1/2π) ∫ e^{-a r²} Omega(r) dr  （符号已由 49h 的验证定死）
基函数候选：
  b1 = Re psi(1/4 + i r/2)
  b2 = 1
  b3 = log(1+r²)
  b4 = log(1+r²/4)
  b5 = r²/(1+r²)
  b6 = log(1+r²/4)/... 等
"""
import json
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 25
rows = json.load(open('_probe_49d.json', encoding='utf-8'))['data']
A_vals = np.array([r[1] for r in rows])
a_vals = np.array([r[0] for r in rows])

G_QUAD = {'n': 600}


def integ(a, fn):
    """(1/2π)∫ e^{-a r²} fn(r) dr，用 Hermite 型变换：r = x/sqrt(a) 后 e^{-x²}"""
    def f(x):
        x = mp.mpf(x)
        r = x / mp.sqrt(a)
        return mp.e ** (-x * x) * fn(r)
    v = mp.quad(f, [-mp.inf, mp.inf])
    return float(v / (2 * mp.pi * mp.sqrt(a)))


def repsi(r):
    return mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r))


bases = {
    'Re psi': [lambda r: repsi(r)],
    'Re psi, 1': [lambda r: repsi(r), lambda r: mp.mpf(1)],
    'Re psi, log(1+r^2)': [lambda r: repsi(r), lambda r: mp.log(1 + r * r)],
    'Re psi, log(1+r^2/4)': [lambda r: repsi(r), lambda r: mp.log(1 + r * r / 4)],
    'Re psi, 1, log(1+r^2)': [lambda r: repsi(r), lambda r: mp.mpf(1),
                              lambda r: mp.log(1 + r * r)],
    'Re psi, 1, log(1+r^2/4)': [lambda r: repsi(r), lambda r: mp.mpf(1),
                                lambda r: mp.log(1 + r * r / 4)],
    'Re psi, 1, r^2/(1+r^2)': [lambda r: repsi(r), lambda r: mp.mpf(1),
                               lambda r: r * r / (1 + r * r)],
}

for name, fs in bases.items():
    cols = []
    for fn in fs:
        cols.append(np.array([integ(a, fn) for a in a_vals]))
    X = np.column_stack(cols)
    coef, *_ = np.linalg.lstsq(X, A_vals, rcond=None)
    pred = X @ coef
    rel = np.linalg.norm(pred - A_vals) / np.linalg.norm(A_vals)
    print('%-28s relres=%.3e   coef=%s'
          % (name, rel, ' '.join('%.6f' % c for c in coef)))

print('\n参考常数： log pi=%.6f  log2=%.6f  gamma=%.6f' % (math.log(math.pi),
                                                        math.log(2), 0.5772156649))