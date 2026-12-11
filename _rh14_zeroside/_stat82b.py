# -*- coding: utf-8 -*-
import math
from collections import Counter, defaultdict

c_rows = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if ln.startswith('-'):
        f = ln.split('|')
        if len(f) == 4: c_rows[int(f[0])] = (int(f[1]), int(f[2]))
tam = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_tam81.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if ln.startswith('-'):
        f = ln.split('|')
        if len(f) == 3: tam[int(f[0])] = int(f[1])

data = []
for d, (c, h) in c_rows.items():
    if c == 0: continue
    t = tam[d]
    data.append((d, c, h, t, 2*c*c//t))

def spear(xs, ys):
    n=len(xs)
    def rank(v):
        s=sorted(range(n),key=lambda i:v[i]); r=[0]*n
        for k,i in enumerate(s): r[i]=k
        return r
    rx,ry=rank(xs),rank(ys); mx=sum(rx)/n; my=sum(ry)/n
    num=sum((rx[i]-mx)*(ry[i]-my) for i in range(n))
    den=math.sqrt(sum((v-mx)**2 for v in rx)*sum((v-my)**2 for v in ry))
    return num/den if den else 0

print('=== A. 按 Tamagawa 类分解（|Δ| 4096–10000）===')
seg=[r for r in data if 4096<=-r[0]<10000]
print('%-6s %5s %8s %8s %10s' % ('tam','N','mean c2','mean Sha','rho(h,Sha)'))
for t in sorted(set(r[3] for r in seg)):
    s=[r for r in seg if r[3]==t]
    print('%-6d %5d %8.2f %8.2f %10s' % (t,len(s),sum(r[1]**2 for r in s)/len(s),
          sum(r[4] for r in s)/len(s), ('%+.3f'%spear([r[2] for r in s],[r[4] for r in s])) if len(s)>=20 else '—'))
print('%-6s %5d %8.2f %8.2f %10.3f' % ('全部',len(seg),sum(r[1]**2 for r in seg)/len(seg),
      sum(r[4] for r in seg)/len(seg), spear([r[2] for r in seg],[r[4] for r in seg])))

print('\n=== B. tam=32 的行 ===')
for r in sorted([r for r in data if r[3]==32], key=lambda x:x[0]):
    print('  D=%6d  c=%2d  h=%3d  Sha=%d  |D|%%8=%d' % (r[0],r[1],r[2],r[4],(-r[0])%8))

print('\n=== C. 哪个局部量决定 tam ===')
g=defaultdict(Counter)
for r in data: g[(-r[0])%8][r[3]]+=1
for k in sorted(g): print('  |D|%%8=%d  %s' % (k, dict(g[k])))

print('\n=== D. 控制 Tamagawa 后 ω 还剩多少 ===')
seg=[r for r in data if 4096<=-r[0]<10000]
def omega(n):
    n=abs(n); k=0; p=2
    while p*p<=n:
        if n%p==0:
            k+=1
            while n%p==0: n//=p
        p += 1 if p==2 else 2
    if n>1: k+=1
    return k
for w in range(1,6):
    s=[r for r in seg if omega(r[0])==w]
    if len(s)<5: continue
    t2=[r for r in s if r[3]==2]
    print('  ω=%d  N=%3d  mean c2=%6.2f  mean Sha=%6.2f  tam8占比=%.2f  (tam=2 子集 mean Sha=%.2f)'
          % (w,len(s),sum(r[1]**2 for r in s)/len(s),sum(r[4] for r in s)/len(s),
             sum(1 for r in s if r[3]==8)/len(s), sum(r[4] for r in t2)/len(t2) if t2 else 0))