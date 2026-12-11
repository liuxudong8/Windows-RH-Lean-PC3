# -*- coding: utf-8 -*-
import math
rows = []
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if not ln.startswith('-'):
        continue
    f = ln.split('|')
    if len(f) == 4:
        rows.append((int(f[0]), int(f[1]), int(f[2])))
nz = [(d, c, h) for d, c, h in rows if c > 0]

def ols(X, y):
    # 正规方程，两个自变量
    n = len(y)
    Xt = [[1.0, a, b] for a, b in X]
    p = 3
    A = [[sum(Xt[i][r] * Xt[i][s] for i in range(n)) for s in range(p)] for r in range(p)]
    Bv = [sum(Xt[i][r] * y[i] for i in range(n)) for r in range(p)]
    # 高斯消元
    for i in range(p):
        piv = max(range(i, p), key=lambda r: abs(A[r][i]))
        A[i], A[piv] = A[piv], A[i]; Bv[i], Bv[piv] = Bv[piv], Bv[i]
        for r in range(i + 1, p):
            f = A[r][i] / A[i][i]
            for s in range(i, p):
                A[r][s] -= f * A[i][s]
            Bv[r] -= f * Bv[i]
    co = [0.0] * p
    for i in range(p - 1, -1, -1):
        s = Bv[i] - sum(A[i][s] * co[s] for s in range(i + 1, p))
        co[i] = s / A[i][i]
    return co

X = [(math.log(-d), math.log(h)) for d, c, h in nz]
y = [math.log(c * c) for d, c, h in nz]
co = ols(X, y)
res = [y[i] - co[0] - co[1] * X[i][0] - co[2] * X[i][1] for i in range(len(y))]
sst = sum((v - sum(y) / len(y)) ** 2 for v in y)
sse = sum(v * v for v in res)
print('log c^2 = %+.3f + %+.3f log|D| %+.3f log h' % tuple(co))
print('R2 = %.3f   N=%d' % (1 - sse / sst, len(y)))

# 只放 log|D|
co2 = ols([(math.log(-d), 1e-9 * i) for i, (d, c, h) in enumerate(nz)], y)
r2 = [y[i] - co2[0] - co2[1] * math.log(-nz[i][0]) for i in range(len(y))]
print('只含 log|D|：%+.3f %+.3f,  R2=%.3f' % (co2[0], co2[1], 1 - sum(v*v for v in r2) / sst))

# 分窗 Spearman
def spear(xs, ys):
    n = len(xs)
    def rank(v):
        s = sorted(range(n), key=lambda i: v[i])
        r = [0] * n
        for k, i in enumerate(s):
            r[i] = k
        return r
    rx, ry = rank(xs), rank(ys)
    mx = sum(rx) / n; my = sum(ry) / n
    num = sum((rx[i] - mx) * (ry[i] - my) for i in range(n))
    den = math.sqrt(sum((v - mx) ** 2 for v in rx) * sum((v - my) ** 2 for v in ry))
    return num / den if den else 0.0

print('\n分段 Spearman(h, c^2)：')
for lo, hi in [(64, 256), (256, 512), (512, 1024), (1024, 2048), (2048, 4096), (4096, 6144), (6144, 10000)]:
    seg = [(d, c, h) for d, c, h in nz if lo <= -d < hi]
    if len(seg) < 15:
        continue
    print('  |D| %5d-%5d  N=%4d  rho=%+.3f' % (lo, hi, len(seg), spear([s[2] for s in seg], [s[1] ** 2 for s in seg])))