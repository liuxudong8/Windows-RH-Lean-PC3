# -*- coding: utf-8 -*-
import io, os
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'

sat = []
for line in io.open(os.path.join(B, '_f3_all.res'), encoding='utf-8'):
    q = line.strip().split('|')
    if len(q) < 3:
        continue
    if q[2] == 'SKIP':
        sat.append((q[0], int(q[1]), None, None))
    else:
        sat.append((q[0], int(q[1]), int(q[2]), int(q[3])))
print('总行 =', len(sat))

# 分组统计
for tag in ('37', '67'):
    rows = [r for r in sat if r[0] == tag]
    skip = [r for r in rows if r[2] is None]
    ok = [r for r in rows if r[2] is not None]
    sat_ok = [r for r in ok if r[3] == 0]
    bad = [r for r in ok if r[3] > 0]
    print('')
    print('%sa1: 总 %d  可测 %d  SKIP %d' % (tag, len(rows), len(ok), len(skip)))
    print('   3-饱和（bad=0）: %d  = %.2f%%' % (len(sat_ok), 100.0*len(sat_ok)/max(1,len(ok))))
    print('   非 3-饱和（bad>0）: %d  = %.2f%%' % (len(bad), 100.0*len(bad)/max(1,len(ok))))
    print('   bad 分布:', dict(Counter(r[3] for r in ok)))

print('')
print('=' * 60)
print('全部合计:')
ok = [r for r in sat if r[2] is not None]
print('  可测 %d 行, 3-饱和 %d (%.2f%%), 非饱和 %d (%.2f%%)' % (
    len(ok),
    sum(1 for r in ok if r[3] == 0), 100.0*sum(1 for r in ok if r[3] == 0)/len(ok),
    sum(1 for r in ok if r[3] > 0), 100.0*sum(1 for r in ok if r[3] > 0)/len(ok)))

# ---- 与解码结果对照 ----
print('')
print('=' * 60)
print('与 BSD 解码的 m 值对照（非饱和行应当对应 m 非整数/偏小）')

dec = {}
for line in io.open(os.path.join(B, '_c94_all.res'), encoding='utf-8'):
    q = line.strip().split('|')
    if len(q) == 8:
        dec[('67', int(q[0]))] = (int(q[6]), q[7])
for line in io.open(os.path.join(B, '_c92_all.res'), encoding='utf-8'):
    q = line.strip().split('|')
    if len(q) == 8:
        dec[('37', int(q[1]))] = (int(q[6]), q[7])

bad_rows = [r for r in ok if r[3] > 0]
print('')
print('非饱和的 %d 行，其解码 m 值：' % len(bad_rows))
for r in sorted(bad_rows, key=lambda x: (x[0], x[1])):
    key = (r[0], r[1])
    m = dec.get(key, ('?', '?'))
    print('  %sa1  d=%8d  bad=%d  m=%s' % (r[0], r[1], r[3], m[0]))

# 反方向：解码 m 异常的行（m<=0 或 resid 大），其饱和状态
print('')
print('解码 m <= 0（即当年给出 1/9、1/4 等子格）的行，饱和状态：')
cnt = 0
for key, (m, resid) in dec.items():
    if m <= 0:
        match = [r for r in ok if (r[0], r[1]) == key]
        st = ('非饱和 bad=%d' % match[0][3]) if match else '未测'
        print('  %sa1  d=%8d  m=%d  -> %s' % (key[0], key[1], m, st))
        cnt += 1
print('  合计 %d 行' % cnt)