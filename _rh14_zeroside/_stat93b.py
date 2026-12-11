# -*- coding: utf-8 -*-
import os, glob, math
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
ncv, ords = {}, {}
for l in open(os.path.join(B,'_c90_all.res'), encoding='utf-8'):
    q=l.strip().split('|')
    if len(q)>=3:
        try: ncv[(q[0],int(q[1]))]=int(q[2])
        except: pass
for l in open(os.path.join(B,'_c91_all.res'), encoding='utf-8'):
    q=l.strip().split('|')
    if len(q)>=3:
        try: ords[(q[0],int(q[1]))]=int(q[2])
        except: pass
D={}
for fn in glob.glob(os.path.join(B,'_c88*_all.res')):
    b=os.path.basename(fn); t='43' if '_c8843' in b else ('89' if '_c8889' in b else '37')
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q=l.strip().split('|')
        if len(q)>=5:
            try: D[(t,int(q[0]))]=int(q[3])
            except: pass
rank2=set(k for k,v in ords.items() if v==2); rank0=set(D)-rank2
sel=[k for k in (rank0|rank2) if k[0]=='37']
def wilson(k,n,z=1.96):
    if n==0: return (0,0)
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))
RANGES=[(3000,10000),(17000,24000),(33000,40000)]
print('37a1 在 67a1 三段区间上的对照：')
out=[]
for lo,hi in RANGES:
    S=[k for k in sel if lo<=abs(k[1])<=hi]
    s0=[k for k in S if k in rank0]; s2=[k for k in S if k in rank2]
    e0=sum(1 for k in s0 if ncv.get(k,0)>0); e2=sum(1 for k in s2 if ncv.get(k,0)>2)
    lo_,hi_=wilson(e0,len(s0))
    print('  %5d-%5d  rows=%4d rank0=%4d Sha偶 %6.2f%% [%.2f,%.2f]  rank2=%3d Sha[2] %5.2f%% (%d例)' % (
        lo,hi,len(S),len(s0),100*e0/len(s0),100*lo_,100*hi_,len(s2),100*e2/len(s2),e2))
    out.append((lo,hi,len(s0),e0,100*e0/len(s0),len(s2),e2))
print()
print('=== 两曲线合计（rank2 层的 Sha[2] 池）===')
print('37a1: 1/933 = 0.107%%  67a1: 0/166 = 0.00%%  合并 1/1099 = %.3f%%' % (100/1099))
print('P(0 | p=0.05, n=166) = %.2e' % (0.95**166))
print('P(0 | p=0.025, n=166) = %.2e' % (0.975**166))
