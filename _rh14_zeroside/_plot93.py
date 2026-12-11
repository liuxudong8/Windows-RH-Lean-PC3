# -*- coding: utf-8 -*-
import os, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

# matched ranges: (label, 37a1 rank0 %, 37a1 n0, 37a1 ev, 37a1 rank2 n, 37a1 rank2 ev,
#                       67a1 rank0 %, 67a1 n0, 67a1 ev, 67a1 rank2 n, 67a1 rank2 ev)
M = [('3k–10k', 21.63, 934, 202, 108, 0, 26.96, 382, 103, 58, 0),
     ('17k–24k', 25.05, 938, 235,  94, 0, 28.53, 389, 111, 51, 0),
     ('33k–40k', 24.62, 926, 228,  84, 0, 32.90, 383, 126, 57, 0)]
def wil(k,n,z=1.96):
    if n==0: return 0
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return 100*h
xs=range(len(M)); w=0.36
fig,ax=plt.subplots(1,2,figsize=(12.8,4.8),dpi=160)
a=ax[0]
a.bar([x-w/2 for x in xs],[m[1] for m in M],w,color='#1f4e79',label='37a1（秩 1 基，w=−1）',
      yerr=[wil(m[3],m[2]) for m in M],capsize=3,error_kw={'lw':1.0})
a.bar([x+w/2 for x in xs],[m[6] for m in M],w,color='#c8791b',label='67a1（秩 0 基，w=+1）',
      yerr=[wil(m[8],m[7]) for m in M],capsize=3,error_kw={'lw':1.0})
for i,m in enumerate(M):
    a.text(i-w/2,m[1]+0.7,'%.1f'%m[1],ha='center',fontsize=7.5)
    a.text(i+w/2,m[6]+0.7,'%.1f'%m[6],ha='center',fontsize=7.5)
a.set_xticks(list(xs)); a.set_xticklabels([m[0] for m in M])
a.set_ylim(0,42); a.set_ylabel('秩 0 层 Sha 偶 占比（%）',fontsize=9)
a.set_xlabel('|Δ| 区间（两曲线共用的三段）',fontsize=9)
a.set_title('面板 A：换了基曲线，秩 0 层的量级照旧',fontsize=10.5)
a.grid(True,axis='y',ls=':',alpha=0.45); a.legend(fontsize=8)

b=ax[1]
FLOOR=0.04
lab=['37a1\n秩 2 层','67a1\n秩 2 层','37a1\n秩 0 层','67a1\n秩 0 层']
vals=[FLOOR,FLOOR,24.77,29.46]
cols=['#1f4e79','#c8791b','#1f4e79','#c8791b']
al=[0.35,0.35,1.0,1.0]
for i,(v,c,aa) in enumerate(zip(vals,cols,al)):
    b.bar(i,v,0.55,color=c,alpha=aa)
b.set_yscale('log'); b.set_ylim(FLOOR,60)
b.set_xticks(range(4)); b.set_xticklabels(lab,fontsize=8.5)
b.set_ylabel('Sha 非平凡率（%，对数轴）',fontsize=9)
b.set_title('面板 B：秩 2 层（0/452）与秩 0 层（约 25–30%）之间',fontsize=10.5)
b.grid(True,which='both',axis='y',ls=':',alpha=0.45)
b.text(0,FLOOR*2.6,'0/286',ha='center',fontsize=9,color='#1f4e79',fontweight='bold')
b.text(1,FLOOR*2.6,'0/166',ha='center',fontsize=9,color='#c8791b',fontweight='bold')
b.text(2,26.5,'24.8%',ha='center',fontsize=9,va='bottom')
b.text(3,31.5,'29.5%',ha='center',fontsize=9,va='bottom')
b.plot([0.0,1.0],[3.0/166*100]*2,color='#c8791b',lw=0.8,ls=':')
b.annotate('秩 2 层 95% 上界 2.3%',xy=(0.55,2.3),xytext=(1.1,7.0),ha='center',fontsize=7.5,
           arrowprops=dict(arrowstyle='->',lw=0.8,color='#555'))
b.text(0.03,0.80,'秩 2 层柱置于坐标下限；两曲线合计 0/452，\n若真实率 5%，出现 0 的概率为 8E−11',
       transform=b.transAxes,fontsize=7.5,va='top')
plt.tight_layout()
out=r'C:\proj2\_rh14_zeroside\93_换基曲线67a1.png'
plt.savefig(out,bbox_inches='tight'); print('saved',out)
