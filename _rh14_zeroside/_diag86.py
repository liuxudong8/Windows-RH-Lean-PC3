# -*- coding: utf-8 -*-
"""诊断：43a1 上 216 行 Sha 非整平方的来源"""
from collections import defaultdict
B = r'C:\proj2\_rh14_zeroside'

rows = {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
        f = s.split('|')
        rows[int(f[0])] = (int(f[1]), int(f[2]), f[3])
tam = {}
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 2 and f[0].startswith('-') and f[1].isdigit():
        tam[int(f[0])] = int(f[1])

R = [(d, c, h, res, tam.get(d)) for d, (c, h, res) in rows.items() if c > 0 and tam.get(d)]
print('L≠0 行 %d' % len(R))

print('\n=== 残差分布（按 |res| 分箱）===')
ex = defaultdict(int)
for d, c, h, res, t in R:
    try:
        v = int(res)
    except ValueError:
        v = 0
    b = 'L0' if res == 'L0' else ('≤-90' if v <= -90 else ('-90~-60' if v <= -60 else ('-60~-20' if v <= -20 else '>-20')))
    ex[b] += 1
print(' ', dict(ex))

print('\n=== 坏残差的行（|res| > 20 的二进制指数，即 c 与 κ 不自洽）===')
bad = [(d, c, t, res) for d, c, h, res, t in R if res != 'L0' and int(res) > -20]
print('  个数 %d' % len(bad))
for d, c, t, res in bad[:22]:
    print('   d=%-6d c=%-3d tam=%-3d res=%s' % (d, c, t, res))

print('\n=== 按 (tam, 残差好坏) 交叉 ===')


def ok(d, c, t):
    num = 2 * c * c
    if num % t:
        return False
    q = num // t
    return int(round(q ** .5)) ** 2 == q


g = defaultdict(lambda: [0, 0, 0])
for d, c, h, res, t in R:
    good_res = (res != 'L0' and int(res) <= -20)
    g[t][0] += 1
    g[t][1] += (1 if good_res else 0)
    g[t][2] += (1 if ok(d, c, t) else 0)
print('  %-6s %-6s %-10s %-10s' % ('tam', 'N', '残差好', 'Sha 整平方'))
for t in sorted(g):
    n, gr, sq = g[t]
    print('  %-6d %-6d %-10d %-10d' % (t, n, gr, sq))

print('\n=== 只用残差好的行，试两种归一化 ===')
GR = [(d, c, t) for d, c, h, res, t in R if res != 'L0' and int(res) <= -20]


def frac2(rows_, mode):
    hit = 0
    for d, c, t in rows_:
        num = 2 * c * c if mode == 'A' else c * c
        if num % t:
            continue
        q = num // t
        if int(round(q ** .5)) ** 2 == q:
            hit += 1
    return hit


print('  A: Sha=2c²/tam  命中 %d / %d' % (frac2(GR, 'A'), len(GR)))
print('  B: Sha=c²/tam    命中 %d / %d' % (frac2(GR, 'B'), len(GR)))

print('\n=== 残差好的行里，tam 的分布 ===')
gg = defaultdict(lambda: [0, 0])
for d, c, t in GR:
    gg[t][0] += 1
    gg[t][1] += (1 if ok(d, c, t) else 0)
for t in sorted(gg):
    n, s = gg[t]
    print('  tam=%-3d N=%-4d  A 成立 %-4d  (%.2f)' % (t, n, s, s / n))

print('\n=== 检查 κ：若真常数是 κ/2 或 2κ，残差会怎样 ===')
# 取残差好且 A 不成立的行，看 c²·2/tam 的平方性
print('  样本（A 不成立但残差好的行）:')
k = 0
for d, c, t in GR:
    if not ok(d, c, t):
        print('   d=%-6d c=%-3d tam=%-3d  2c²/tam=%.3f  c²/tam=%.3f  4c²/tam=%.3f'
              % (d, c, t, 2 * c * c / t, c * c / t, 4 * c * c / t))
        k += 1
        if k >= 15:
            break