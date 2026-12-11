# -*- coding: utf-8 -*-
import os, glob, math
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
def wil(k,n,z=1.96):
    if n==0: return (0,0)
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))

# ---- p0: 四曲线，cs = round(sqrt(#Sha)) > 1 视为非平凡 ----
D = {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    b=os.path.basename(fn); t='43' if '_c8843' in b else ('89' if '_c8889' in b else '37')
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q=l.strip().split('|')
        if len(q)>=5:
            try: D[(t,int(q[0]))]=(int(q[3]),int(q[2]))
            except: pass
ords={}
for l in open(os.path.join(B,'_c91_all.res'), encoding='utf-8'):
    q=l.strip().split('|')
    if len(q)>=3:
        try: ords[(q[0],int(q[1]))]=int(q[2])
        except: pass
rank2_37=set(k for k,v in ords.items() if v==2)
p0={}
for t in ('37','43','89'):
    S=[(k,v) for k,v in D.items() if k[0]==t and k not in rank2_37 and v[0]>0]
    n=len(S); e=sum(1 for k,v in S if v[0]>1); p0[t]=(n,e)
# 67a1
r67=[]
for fn in sorted(glob.glob(os.path.join(B,'_c93_s*.res'))):
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q=l.strip().split('|')
        if len(q)==6 and q[0].startswith('-') and q[1]=='1':
            r67.append((int(q[0]), int(q[3]), int(q[2])))
n67=len(r67); e67=sum(1 for d,cs,cv in r67 if cs>1); p0['67']=(n67,e67)

print('=== p0（秩 0 层，总 Sha 非平凡率）===')
N0=E0=0
for t in ('37','43','89','67'):
    n,e=p0[t]; lo,hi=wil(e,n); N0+=n; E0+=e
    print(' %sa1  %4d/%4d = %5.2f%%  [%.2f, %.2f]' % (t,e,n,100*e/n,100*lo,100*hi))
lo,hi=wil(E0,N0)
print(' 合计  %4d/%4d = %5.2f%%  [%.2f, %.2f]' % (E0,N0,100*E0/N0,100*lo,100*hi))

# ---- p2: 37a1 全量 + 67a1 140 ----
d92=[l.strip().split('|') for l in open(os.path.join(B,'_c92_all.res'),encoding='utf-8') if l.strip()]
ok92=[r for r in d92 if len(r)==8 and int(r[6])>=0]
n37=len(ok92); e37=sum(1 for r in ok92 if int(r[6])>1)
d94=[l.strip().split('|') for l in open(os.path.join(B,'_c94_all.res'),encoding='utf-8') if l.strip()]
ok94=[r for r in d94 if len(r)==8 and int(r[6])>=0]
n67r=len(ok94); e67r=sum(1 for r in ok94 if int(r[6])>1)
print()
print('=== p2（秩 2 层，总 Sha 非平凡率）===')
for nm,n,e in [('37a1',n37,e37),('67a1',n67r,e67r)]:
    lo,hi=wil(e,n)
    print(' %s  %4d/%4d = %5.3f%%  [%.3f, %.3f]' % (nm,e,n,100*e/n,100*lo,100*hi))
lo,hi=wil(e37+e67r, n37+n67r)
print(' 合计  %4d/%4d = %5.3f%%  [%.3f, %.3f]' % (e37+e67r,n37+n67r,100*(e37+e67r)/(n37+n67r),100*lo,100*hi))
print()
print('比值 = %.0f 倍 (%.2f%% / %.3f%%)' % ((E0/N0)/((e37+e67r)/(n37+n67r)), 100*E0/N0, 100*(e37+e67r)/(n37+n67r)))
print('秩2 层若真实率=30%%（与秩0同量级），出现 %d 例中仅 %d 例的概率 = %.1e' % (
    n37+n67r, e37+e67r, math.exp((n37+n67r)*math.log(1-0.30))))
print()
print('=== 秩 2 层 Sha=1 占比 ===')
print('37a1: %d/%d = %.2f%%   67a1: %d/%d = %.2f%%   合计 %d/%d = %.2f%%' % (
    n37-e37,n37,100*(n37-e37)/n37, n67r-e67r,n67r,100*(n67r-e67r)/n67r,
    (n37+n67r)-(e37+e67r), n37+n67r, 100*((n37+n67r)-(e37+e67r))/(n37+n67r)))
