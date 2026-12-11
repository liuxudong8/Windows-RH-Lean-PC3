# -*- coding: utf-8 -*-
import math
from collections import Counter

rows = []
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if not ln.startswith('-'):
        continue
    f = ln.split('|')
    if len(f) != 4:
        continue
    rows.append((int(f[0]), int(f[1]), int(f[2]), f[3]))

nz = [r for r in rows if r[1] > 0]
zero = [r for r in rows if r[1] == 0]
print('total %d   nonzero %d   L0 %d (%.1f%%)' % (len(rows), len(nz), len(zero), 100*len(zero)/len(rows)))
print('max |D| =', max(-r[0] for r in rows))
print('max c = %d  at D = %d' % (max(r[1] for r in nz), [r[0] for r in nz if r[1]==max(x[1] for x in nz)][0]))
print('max h seen =', max(r[2] for r in rows))
# 残差全部为零？
worst = max(int(r[3]) for r in nz)
print('worst residual exponent =', worst, '(10^%d)' % worst)

print('\n--- 按 |D| 的二进制分箱 ---')
print('%-13s %5s %5s %5s %5s %8s %8s %9s' % ('bin', 'N', 'nz', 'L0', 'maxc', 'mean c', 'mean c2', 'log|D|'))
bins = [(4,16),(16,64),(64,256),(256,1024),(1024,2048),(2048,4096),(4096,8192),(8192,16384)]
fit = []
for lo, hi in bins:
    tot = [r for r in rows if lo <= -r[0] < hi]
    sel = [r for r in nz if lo <= -r[0] < hi]
    if not sel:
        continue
    lg = math.log(math.sqrt(lo*hi))
    mc = sum(r[1] for r in sel)/len(sel)
    m2 = sum(r[1]**2 for r in sel)/len(sel)
    print('%-13s %5d %5d %5d %5d %8.3f %8.3f %9.3f' % ('%d-%d'%(lo,hi), len(tot), len(sel), len(tot)-len(sel), max(r[1] for r in sel), mc, m2, lg))
    if len(sel) >= 10:
        fit.append((lg, m2))

mx = sum(p[0] for p in fit)/len(fit); my = sum(p[1] for p in fit)/len(fit)
sl = sum((p[0]-mx)*(p[1]-my) for p in fit)/sum((p[0]-mx)**2 for p in fit)
print('\nmean c^2 = %.4f * log|D| + %.4f    (over %d bins)' % (sl, my-sl*mx, len(fit)))
print('mean c   ~ %.3f * sqrt(log|D|)' % (math.sqrt(sl)))

print('\nc 频次:')
cd = Counter(r[1] for r in nz)
for k in sorted(cd):
    print('  c=%2d : %4d  (%.1f%%)' % (k, cd[k], 100*cd[k]/len(nz)))

print('\nc >= 10 的行:')
for d,c,h,e in nz:
    if c >= 10:
        print('  D=%6d  c=%2d  h=%2d' % (d,c,h))

print('\n按 h 分组（c 与 h 有没有关系）:')
hb = [(1,2),(2,5),(6,10),(11,20),(21,100)]
for lo,hi in hb:
    sel=[r for r in nz if lo<=r[2]<=hi]
    if sel:
        print('  h %3d-%-3d  N=%4d  mean c=%6.3f  mean c2=%7.3f' % (lo,hi,len(sel),sum(r[1] for r in sel)/len(sel),sum(r[1]**2 for r in sel)/len(sel)))