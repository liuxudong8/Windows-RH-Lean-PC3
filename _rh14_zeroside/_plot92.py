import os, math, glob
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False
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
allrows=rank0|rank2
ds=sorted(abs(k[1]) for k in allrows); cuts=[ds[int(len(ds)*i/10)] for i in range(1,10)]
def binf(a): return sum(1 for c in cuts if a>c)
def wilson(k,n,z=1.96):
    if n==0: return (0,0)
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))
xs=[]; r0=[]; r0lo=[]; r0hi=[]; r2=[]; r2hi=[]; lab=[]
for b in range(10):
    k0=[k for k in rank0 if binf(abs(k[1]))==b]; k2=[k for k in rank2 if binf(abs(k[1]))==b]
    e0=sum(1 for k in k0 if ncv.get(k,0)>0); e2=sum(1 for k in k2 if ncv.get(k,0)>2)
    lo,hi=wilson(e0,len(k0))
    xs.append(b+1); lab.append('%d-%d'%(min(abs(k[1]) for k in k0), max(abs(k[1]) for k in k0)))
    r0.append(100*e0/len(k0)); r0lo.append(100*lo); r0hi.append(100*hi)
    r2.append(100*e2/len(k2)); r2hi.append(100*min(1,3/len(k2)))

FLOOR=0.03
fig,ax=plt.subplots(1,2,figsize=(12.6,4.6),dpi=160)
a=ax[0]
a.errorbar(xs, r0, yerr=[ [max(1e-3,x-y) for x,y in zip(r0,r0lo)], [max(1e-3,y-x) for x,y in zip(r0,r0hi)] ],
           fmt='o', color='#1f4e79', ms=5.5, lw=1.2, capsize=2.5, label='秩 0 层：Sha 偶（nCv ≥ 2）')
a.plot(xs, [max(r,FLOOR) for r in r2], 's', color='#c0392b', ms=5.5,
       label='秩 2 层：Sha[2] ≠ 0（nCv ≥ 4）')
for x,h in zip(xs,r2hi):
    if h>0: a.plot([x,x],[FLOOR,h],color='#c0392b',lw=0.9,alpha=0.55)
    else: a.plot([x,x],[FLOOR,3/93*100],color='#c0392b',lw=0.9,alpha=0.25)
a.set_yscale('log'); a.set_ylim(FLOOR, 100)
a.set_xticks(xs); a.set_xticklabels(lab, rotation=45, ha='right', fontsize=7.5)
a.set_xlabel('|Δ| 十分位区间', fontsize=9)
a.set_ylabel('非平凡 Sha 的行内占比（%）', fontsize=9)
a.yaxis.set_major_formatter(FuncFormatter(lambda v,_: ('%g'%v)))
a.set_title('面板 A：非平凡 Sha 密度随 |Δ| 的分布', fontsize=10.5)
a.grid(True, which='both', axis='y', ls=':', alpha=0.45)
a.legend(fontsize=8, loc='upper right', framealpha=0.9)
a.plot([xs[5]],[r2[5]],'s',color='#c0392b',ms=6.5,mfc='none',mew=1.4)
a.text(0.03,0.06,'秩 0：2107/7962 = 26.46%\n秩 2：1/933 = 0.107%（247 倍）\nP(X≤1 | p=0.2646) = 9.5E−123\n红方块置于坐标下限；竖线为 0 事件的 3/n 上界',
       transform=a.transAxes, fontsize=8, va='bottom')

b=ax[1]
rr=[]
for bb in range(10):
    S=[k for k in allrows if binf(abs(k[1]))==bb]
    rr.append(100*sum(1 for k in S if k in rank2)/len(S))
b2=b.bar(xs, rr, color='#7f8c8d', width=0.62)
b.axhline(10.47, color='#c0392b', ls='--', lw=1.1, label='全族 10.47%')
for x,v in zip(xs,rr):
    b.text(x, v+0.18, '%.1f'%v, ha='center', va='bottom', fontsize=7.5)
b.set_xticks(xs); b.set_xticklabels(lab, rotation=45, ha='right', fontsize=7.5)
b.set_ylim(0,17)
b.set_xlabel('|Δ| 十分位区间', fontsize=9)
b.set_ylabel('解析秩 = 2 的行占比（%）', fontsize=9)
b.set_title('面板 B：秩 2 层自身的密度', fontsize=10.5)
b.grid(True, axis='y', ls=':', alpha=0.45)
b.legend(fontsize=8, loc='lower left')
plt.tight_layout()
out=os.path.join(B,'92_nCv密度检验.png')
plt.savefig(out, bbox_inches='tight')
print('saved', out)

