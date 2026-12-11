# -*- coding: utf-8 -*-
"""合并 _c84w_1..4.res 与 _c81b.res 的 t=1 部分，输出 _c84w_clean.res 并给诊断"""
import os
from collections import Counter

base = r'C:\proj2\_rh14_zeroside'
rows = {}
raw = 0
bad = []
for i in (1, 2, 3, 4):
    p = os.path.join(base, '_c84w_%d.res' % i)
    if not os.path.exists(p):
        print('缺', p)
        continue
    for ln in open(p, encoding='utf-8', errors='ignore'):
        ln = ln.strip()
        if not ln.startswith('-'):
            continue
        f = ln.split('|')
        if len(f) != 4:
            bad.append(ln)
            continue
        try:
            d = int(f[0]); c = int(f[1]); h = int(f[2])
        except ValueError:
            bad.append(ln)
            continue
        raw += 1
        rows[d] = (c, h, f[3])

print('新跑的原始数据行:', raw, ' 去重后:', len(rows), ' 格式异常:', len(bad))
if bad:
    print('异常样例:', bad[:5])

def isprime(n):
    n = abs(n)
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def is_t1(d):
    """t=1 ⟺ |Δ| 是素判别式"""
    return isprime(d) or -d in (4, 8)


old = {}
for ln in open(os.path.join(base, '_c81b.res'), encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 4 and f[0].startswith('-'):
        d = int(f[0])
        if d >= -10000 and is_t1(d):
            old[d] = (int(f[1]), int(f[2]), f[3])

# 只保留 |d| 为素数、≡ -1 mod 4 的基本判别式（即 t=1）
new_t1 = {d: v for d, v in rows.items() if is_t1(d)}
print('新增里 |d| ≡ 3 mod 4 的:', len(new_t1))
# 与旧数据重叠检查
ov = [d for d in new_t1 if d in old]
print('与旧数据重叠:', len(ov))
disagree = [d for d in ov if new_t1[d][0] != old[d][0]]
print('重叠且 c 不一致:', len(disagree), disagree[:5])

allr = dict(old)
for d, v in new_t1.items():
    if d not in allr:
        allr[d] = v

print('合并 t=1 总行数:', len(allr))
print('|Δ| 范围: %d – %d' % (min(-d for d in allr), max(-d for d in allr)))

# 残差质量
def expo(s):
    try:
        return int(s)
    except ValueError:
        return None

res = [(d, expo(v[2])) for d, v in allr.items() if v[0] > 0]
L0 = [d for d, v in allr.items() if v[0] == 0]
exs = [e for d, e in res if e is not None]
print('L≠0 行 %d，L=0 行 %d' % (len(res), len(L0)))
if exs:
    print('残差指数 max=%d  (越小越好, -100 量级即 30 位精度下干净)' % max(exs))

# c 的奇偶
cvals = [v[0] for v in allr.values() if v[0] > 0]
print('c 偶占比 %.4f (%d/%d)' % (sum(1 for c in cvals if c % 2 == 0) / len(cvals),
                               sum(1 for c in cvals if c % 2 == 0), len(cvals)))
print('c 最大值', max(cvals))

with open(os.path.join(base, '_c84w_clean.res'), 'w', encoding='utf-8') as fh:
    for d in sorted(allr, reverse=True):
        c, h, r = allr[d]
        fh.write('%d|%d|%d|%s\n' % (d, c, h, r))
print('已写 _c84w_clean.res')
print('新增部分的 P(c 偶) %.4f (%d/%d)'
      % (sum(1 for v in new_t1.values() if v[0] > 0 and v[0] % 2 == 0) / max(1, len(new_t1)),
         sum(1 for v in new_t1.values() if v[0] > 0 and v[0] % 2 == 0), len(new_t1)))
print('旧部分的 P(c 偶) %.4f (%d/%d)'
      % (sum(1 for v in old.values() if v[0] > 0 and v[0] % 2 == 0) / max(1, len(old)),
         sum(1 for v in old.values() if v[0] > 0 and v[0] % 2 == 0), len(old)))