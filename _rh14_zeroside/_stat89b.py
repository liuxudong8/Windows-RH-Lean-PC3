# -*- coding: utf-8 -*-
"""89b：Sel2 与 Sha 奇偶的联合表；确定性格子是不是 \"Sel2 恒为 0\" """
import glob, math
from collections import Counter

B = r'C:\proj2\_rh14_zeroside'


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def load_shafile(fn):
    sh = {}
    for ln in open(fn, encoding='utf-8'):
        f = ln.strip().split('|')
        if len(f) != 5 or f[1] == '0':
            continue
        sh[int(f[0])] = (int(f[2]), int(f[3]) ** 2)
    return sh


def load_rank(tag):
    rk = {}
    for fn in glob.glob(B + r'\_c89b%s_*.res' % tag):
        for ln in open(fn, encoding='utf-8', errors='ignore'):
            f = ln.strip().split('|')
            if len(f) != 3 or f[0].startswith('#'):
                continue
            rk[int(f[0])] = (int(f[1]), int(f[2]))
    return rk


CURVES = [('37', '37a1', B + r'\_c88_all.res'),
          ('43', '43a1', B + r'\_c8843_all.res'),
          ('89', '89a1', B + r'\_c8889_all.res')]

DATA = {}
for tag, name, sf in CURVES:
    sh = load_shafile(sf)
    rk = load_rank(tag)
    rows = []
    for d, (tam, sha) in sh.items():
        if d not in rk:
            continue
        N = -d
        rows.append(dict(d=d, N=N, tam=tam, sha=sha, r=rk[d][0], s=rk[d][1],
                         e=min(v2(N), 4)))
    DATA[tag] = rows
    print('%s n=%d  rank 下界 %s  2-Selmer 上界 s %s' % (
        name, len(rows), dict(sorted(Counter(r['r'] for r in rows).items())),
        dict(sorted(Counter(r['s'] for r in rows).items()))))

print('\n===== A  (s, v2(#Sha)) 联合表：2-Selmer 维数 vs L 值反推的 2-进赋值 =====')
for tag, name, _ in CURVES:
    rows = DATA[tag]
    tab = Counter((r['s'], v2(r['sha'])) for r in rows)
    print('  %s' % name)
    for s in sorted(set(k[0] for k in tab)):
        line = '    s=%d : ' % s
        for vv in sorted(set(k[1] for k in tab if k[0] == s)):
            line += 'v2=%-2d %-5d  ' % (vv, tab[(s, vv)])
        print(line)
    agree = sum(1 for r in rows if (r['s'] == 0) == (r['sha'] % 2 == 1))
    print('    \"s=0 ⟺ Sha 奇\" 一致率 %d/%d' % (agree, len(rows)))

# 合并三曲线
ALL = []
for tag, name, _ in CURVES:
    for r in DATA[tag]:
        r = dict(r); r['curve'] = name; ALL.append(r)
print('\n  合并 %d 行：' % len(ALL))
tab = Counter((r['s'], v2(r['sha'])) for r in ALL)
for s in sorted(set(k[0] for k in tab)):
    line = '    s=%d : ' % s
    for vv in sorted(set(k[1] for k in tab if k[0] == s)):
        line += 'v2=%-2d %-5d  ' % (vv, tab[(s, vv)])
    print(line)

print('\n===== B  五个确定性格子：s 是否恒为 0 =====')
cells = [('37a1', '37', 0, 1), ('37a1', '37', 2, 1), ('43a1', '43', 3, 1),
         ('89a1', '89', 2, 2), ('89a1', '89', 3, 2)]
for name, tag, e, tm in cells:
    cell = [r for r in DATA[tag] if r['e'] == e and r['tam'] == tm]
    print('  %s (%d,%d) n=%4d | s 分布 %s | Sha 奇 %d/%d' % (
        name, e, tm, len(cell), dict(sorted(Counter(r['s'] for r in cell).items())),
        sum(1 for r in cell if r['sha'] % 2), len(cell)))

print('\n===== C  非确定性格子：s 分布 =====')
for name, tag, e, tm in (('37a1', '37', 3, 2), ('37a1', '37', 0, 4), ('43a1', '43', 0, 2),
                         ('89a1', '89', 0, 2), ('37a1', '37', 0, 16), ('89a1', '89', 3, 8)):
    cell = [r for r in DATA[tag] if r['e'] == e and r['tam'] == tm]
    print('  %s (%d,%2d) n=%4d | s 分布 %s | P(Sha 奇)=%.3f' % (
        name, e, tm, len(cell), dict(sorted(Counter(r['s'] for r in cell).items())),
        sum(1 for r in cell if r['sha'] % 2) / len(cell)))

print('\n===== D  (3,2) 矛盾在 s 上 =====')
for name, tag in (('37a1', '37'), ('89a1', '89')):
    cell = [r for r in DATA[tag] if r['e'] == 3 and r['tam'] == 2]
    print('  %s (3,2): s 分布 %s ; v2(Sha) 分布 %s' % (
        name, dict(sorted(Counter(r['s'] for r in cell).items())),
        dict(sorted(Counter(v2(r['sha']) for r in cell).items()))))

print('\n===== E  按 s 分组的总体 P(Sha 奇) =====')
for s in (0, 2):
    sub = [r for r in ALL if r['s'] == s]
    p = sum(1 for r in sub if r['sha'] % 2) / len(sub)
    print('  s=%d : %d 行，P(Sha 奇) = %.4f' % (s, len(sub), p))
print('  若 Sel2 = Sha[2] 精确成立，s=0 组应 100%%、s=2 组应 0%%')