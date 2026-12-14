# -*- coding: utf-8 -*-
import io, os
from collections import defaultdict, Counter
B = r'C:\proj2\_rh14_zeroside'

# 三次抽样，每行三条记录（因为顺序固定：37 全表 + 67 全表，重复三次）
per_run = []
for k, fn in enumerate(['_f3_3x.res']):
    lines = [l.strip() for l in io.open(os.path.join(B, fn), encoding='utf-8') if l.strip()]
    n = len(lines) // 3
    for r in range(3):
        per_run.append(lines[r * n:(r + 1) * n])

rows = defaultdict(list)   # (tag,d) -> [stats per run]
for run in per_run:
    for line in run:
        q = line.split('|')
        if len(q) < 3:
            continue
        tag, d = q[0], int(q[1])
        if q[2] == 'SKIP':
            rows[(tag, d)].append(None)
        else:
            rows[(tag, d)].append(int(q[3]))

print('总行（去重）=', len(rows))
print()

# 每行的状态：三次都 SKIP / 至少测一次 / 是否有失败
always_skip = [k for k, v in rows.items() if all(x is None for x in v)]
tested = [k for k, v in rows.items() if any(x is not None for x in v)]
ever_bad = [k for k, v in rows.items() if any((x is not None and x > 0) for x in v)]
always_bad = [k for k, v in rows.items() if v and all((x is not None and x > 0) for x in v if x is not None) and any(x is not None for x in v)]
always_ok = [k for k, v in rows.items() if any(x is not None for x in v) and all((x is None or x == 0) for x in v)]

print('三次都 SKIP（ellrank 没给出两组点）=', len(always_skip))
print('至少测到一次 =', len(tested))
print('  三次全部 3-饱和 =', len(always_ok), '= %.2f%%' % (100.0 * len(always_ok) / len(tested)))
print('  至少一次非饱和 =', len(ever_bad), '= %.2f%%' % (100.0 * len(ever_bad) / len(tested)))
print('  三次全部非饱和 =', len(always_bad))
print()
if ever_bad:
    print('非饱和行的明细（tag, d, 三次的 bad 值）:')
    for k in sorted(ever_bad):
        print('   %sa1  d=%8d   %s' % (k[0], k[1], rows[k]))
print()
# 分曲线
for tag in ('37', '67'):
    sub = [k for k in tested if k[0] == tag]
    ok = [k for k in sub if all((x is None or x == 0) for x in rows[k])]
    print('%sa1: 可测 %d，三抽样全饱和 %d (%.2f%%)' % (tag, len(sub), len(ok), 100.0 * len(ok) / max(1, len(sub))))