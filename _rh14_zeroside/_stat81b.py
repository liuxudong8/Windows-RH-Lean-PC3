# -*- coding: utf-8 -*-
import math
from collections import Counter
rows = []
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if not ln.startswith('-'):
        continue
    f = ln.split('|')
    if len(f) == 4:
        rows.append((int(f[0]), int(f[1]), int(f[2])))
nz = [r for r in rows if r[1] > 0]

bins = [(4,16),(16,64),(64,256),(256,1024),(1024,2048),(2048,4096),(4096,8192),(8192,10000)]
pts = []
print('%-12s %5s %6s %6s %8s %8s' % ('bin','N','meanlg','maxc','mean c','mean c2'))
for lo,hi in bins:
    sel=[r for r in nz if lo<=-r[0]<hi]
    if not sel: continue
    ml=sum(math.log(-r[0]) for r in sel)/len(sel)
    mc=sum(r[1] for r in sel)/len(sel); m2=sum(r[1]**2 for r in sel)/len(sel)
    print('%-12s %5d %6.3f %6d %8.3f %8.3f' % ('%d-%d'%(lo,hi),len(sel),ml,max(r[1] for r in sel),mc,m2))
    if len(sel)>=20: pts.append((ml,m2,len(sel)))
# 加权最小二乘
W=sum(p[2] for p in pts); mx=sum(p[0]*p[2] for p in pts)/W; my=sum(p[1]*p[2] for p in pts)/W
sl=sum(p[2]*(p[0]-mx)*(p[1]-my) for p in pts)/sum(p[2]*(p[0]-mx)**2 for p in pts)
print('\n加权拟合（去掉截断的最后一箱也行，看下面）')
for drop_last in (False,True):
    q = pts[:-1] if drop_last else pts
    W=sum(p[2] for p in q); mx=sum(p[0]*p[2] for p in q)/W; my=sum(p[1]*p[2] for p in q)/W
    s=sum(p[2]*(p[0]-mx)*(p[1]-my) for p in q)/sum(p[2]*(p[0]-mx)**2 for p in q)
    print('  去末箱=%s  mean c2 = %.3f log|D| %+.3f   典型 c = %.2f sqrt(log|D|)' % (drop_last, s, my-s*mx, math.sqrt(s)))

print('\n--- h 与 c 的二维交叉（控制 |D|）---')
for lo,hi in [(1024,4096),(4096,10000)]:
    sel=[r for r in nz if lo<=-r[0]<hi]
    med=sorted(r[2] for r in sel)[len(sel)//2]
    a=[r for r in sel if r[2]<=med]; b=[r for r in sel if r[2]>med]
    print('|D| %d-%d  中位 h=%d：h<=med N=%d mean c2=%.2f | h>med N=%d mean c2=%.2f' % (
        lo,hi,med,len(a),sum(r[1]**2 for r in a)/len(a),len(b),sum(r[1]**2 for r in b)/len(b)))

print('\nL0 比例:', round(100*len([r for r in rows if r[1]==0])/len(rows),1),'%')
print('c>=11 行数:', len([r for r in nz if r[1]>=11]), ' c>=15:', len([r for r in nz if r[1]>=15]))