# -*- coding: utf-8 -*-
"""60: de Bruijn-Newman 常数 t* 的第一次数值尝试。

H_t(z) = int e^{t u^2} Phi(u) e^{izu} du,  H_0 = Xi
       = sum_k c_k(t) z^{2k}
c_k(t) = sum_j (-1)^j t^j / j! * p_{k+j} * (2k+2j)!/(2k)!

H_t 零点全实 <=> 矩序列 c_k 的 Hankel 矩阵正定（Stieltjes 型，y = z^2 > 0）

思路：t 从负到正扫，找正定性开始失效的 t。
"""
import json
import os
import mpmath as mp

mp.mp.dps = 100
BASE = r'C:\proj2\_rh14_zeroside'


def load_p():
    for fn in ('_probe_57_p_n25.json', '_probe_57_p_high.json', '_probe_57_p_n30.json'):
        path = os.path.join(BASE, fn)
        if not os.path.exists(path):
            continue
        d = json.load(open(path, encoding='utf-8'))
        if isinstance(d, dict):
            for key in ('p', 'pj', 'p_j', 'coeffs', 'moments'):
                if key in d:
                    d = d[key]
                    break
            else:
                if all(k.lstrip('-').isdigit() for k in d):
                    d = [d[k] for k in sorted(d, key=lambda x: int(x))]
        if isinstance(d, list) and len(d) > 5:
            print('loaded', fn, 'len =', len(d), 'first =', d[0])
            return [mp.mpf(str(x)) for x in d]
    raise RuntimeError('no p file')


p = load_p()
# 保证含 p_0：若首元素约 2.3e-2 则视为 p_1，前插 Xi(0)
if abs(p[0] - mp.mpf('0.02310499')) < mp.mpf('1e-4'):
    p = [mp.mpf('0.49712077818831411')] + p
J = len(p) - 1
print('J(max index) =', J)

N = 20
T_GRID = [mp.mpf(str(x)) for x in
          [-0.4, -0.3, -0.2, -0.1, 0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6, 0.8, 1.0]]


def coeffs(t, N):
    c = []
    for k in range(N + 1):
        s = mp.mpf(0)
        for j in range(0, J - k + 1):
            fac = mp.factorial(2 * k + 2 * j) / mp.factorial(2 * k)
            s += (mp.mpf(-1) ** j) * (t ** j) / mp.factorial(j) * p[k + j] * fac
        c.append(s)
    return c


def hankel_min_eig(c, N):
    c0 = c[0]
    A = [[c[i + jj] / c0 for jj in range(N)] for i in range(N)]
    L = [[mp.mpf(0)] * N for _ in range(N)]
    piv = []
    for i in range(N):
        for j in range(i + 1):
            s = A[i][j]
            for k in range(j):
                s -= L[i][k] * L[j][k]
            if i == j:
                piv.append(s)
                if s <= 0:
                    return s, None
                L[i][i] = mp.sqrt(s)
            else:
                L[i][j] = s / L[j][j]
    return min(piv), max(piv)


print('\n   t      min_pivot         max_pivot       |c0|')
rows = []
for t in T_GRID:
    try:
        c = coeffs(t, 2 * N - 2)
        mn, mx = hankel_min_eig(c, N)
    except Exception as e:
        import traceback
        print('%6.3f  FAIL' % t)
        traceback.print_exc()
        continue
    if mx is None:
        print('%6.3f  %16.6e   (negative pivot hit)' % (t, mn))
        rows.append(dict(t=float(t), min=float(mn), max=None, c0=float(abs(c[0]))))
        continue
    rows.append(dict(t=float(t), min=float(mn), max=float(mx), c0=float(abs(c[0]))))
    print('%6.3f  %16.6e  %16.6e  %12.4e' % (t, mn, mx, abs(c[0])))

json.dump(rows, open(os.path.join(BASE, '_probe_60_lambda.json'), 'w'), indent=1)
print('\nsaved _probe_60_lambda.json')