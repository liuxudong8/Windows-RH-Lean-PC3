# -*- coding: utf-8 -*-
"""56: Gauss 节点 vs 真实支撑点的收敛律（Lanczos on discrete measure）"""
import json
import numpy as np

OUT = r'C:\proj2\_rh14_zeroside'
GAM = json.load(open(OUT + r'\_probe_47_gammas.json'))
gams = np.array([float(x) for x in GAM])
y = 1.0 / gams ** 2            # descending, y[0] = y_1
w = y.copy()                   # masses y_k
q0 = w.sum()
print('n points =', len(y), ' q0 = sum y_k =', q0)
print('y_1 =', y[0], ' y_2 =', y[1], ' ratio y_2/y_1 =', y[1] / y[0])

# scale to avoid any overflow (none here, range 5e-3..1.5e-6)
ymax = y.max()
ys = y / ymax
ws = w / ymax


def lanczos_T(ys, ws, N, full_reorth=True):
    n = len(ys)
    V = np.zeros((n, N))
    alpha = np.zeros(N)
    beta = np.zeros(N)
    v = np.sqrt(ws) / np.sqrt(ws.sum())
    V[:, 0] = v
    for j in range(N):
        u = ys * V[:, j]
        alpha[j] = np.dot(V[:, j], u)
        u = u - alpha[j] * V[:, j]
        if j > 0:
            u = u - beta[j] * V[:, j - 1]
        if full_reorth:
            for k in range(j + 1):
                u -= np.dot(V[:, k], u) * V[:, k]
        if j + 1 < N:
            b = np.linalg.norm(u)
            beta[j + 1] = b
            if b > 1e-14:
                V[:, j + 1] = u / b
            else:
                break
    T = np.diag(alpha)
    if N > 1:
        T += np.diag(beta[1:N], 1) + np.diag(beta[1:N], -1)
    return T


print('\n  N    x_1^G (max node)   |x1-y1|/y1     x_2^G         |x2-y2|/y2')
rows = []
for N in [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60]:
    T = lanczos_T(ys, ws, N)
    ev = np.sort(np.linalg.eigvalsh(T))[::-1] * ymax
    x1 = ev[0]
    d1 = abs(x1 - y[0]) / y[0]
    if N >= 2:
        x2 = ev[1]
        d2 = abs(x2 - y[1]) / y[1]
    else:
        x2, d2 = float('nan'), float('nan')
    rows.append((N, x1, d1, x2, d2))
    print('  %3d  %.10e   %.4e    %.10e  %.4e' % (N, x1, d1, x2, d2))

# fit decay of d1
Ns = np.array([r[0] for r in rows if r[3] > 10], dtype=float)
d1s = np.array([r[2] for r in rows if r[3] > 10])
ok = d1s > 0
if ok.sum() >= 3:
    coef = np.polyfit(Ns[ok], np.log10(d1s[ok]), 1)
    print('\nlog10|d1| vs N fit: slope = %.4f per step, intercept = %.2f' % (coef[0], coef[1]))
    print('implied ratio per step = %.4f' % (10 ** coef[0]))

# weights check
T = lanczos_T(ys, ws, 10)
ev, evec = np.linalg.eigh(T)
idx = np.argsort(ev)[::-1]
print('\nN=10 nodes and Gauss weights (scaled back by q0):')
for k in range(min(6, 10)):
    print('  k=%d  x=%.6e  w=%.6e   (true y=%.6e, mass=%.6e)'
          % (k + 1, ev[idx[k]] * ymax, q0 * evec[0, idx[k]] ** 2, y[k], w[k]))