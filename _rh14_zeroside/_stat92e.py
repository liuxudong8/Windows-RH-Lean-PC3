import os, math, glob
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
allrows = rank0 | rank2

# binomial tail P(X<=1 | n=933, p=0.264632)
n, p = 933, 2107/7962
tail = (1-p)**n + n*p*(1-p)**(n-1)
print('P(X<=1 | n=933,p=0.2646) = %.3e  (log10 = %.1f)' % (tail, math.log10(tail)))
print('expected nCv>2 in rank2 if rank-independent = %.1f' % (n*p))

# rank2 density by |d| decile over all rows
ds = sorted(abs(k[1]) for k in allrows)
cuts = [ds[int(len(ds)*i/10)] for i in range(1,10)]
def binf(a):
    return sum(1 for c in cuts if a>c)
per = {}
for k in allrows:
    b = binf(abs(k[1])); per.setdefault(b, [0,0])
    per[b][0] += 1
    if k in rank2: per[b][1] += 1
print()
print('bin  |d|区间           行数   rank2率')
for b in range(10):
    tot, r2 = per[b]
    kk=[k for k in allrows if binf(abs(k[1]))==b]
    print('%d  %5d-%-6d  %5d   %5.2f%%' % (b, min(abs(k[1]) for k in kk), max(abs(k[1]) for k in kk), tot, 100*r2/tot))

# by curve
print()
for t in ('37','43','89'):
    S=[k for k in allrows if k[0]==t]
    r2n=len([k for k in S if k in rank2])
    e0=len([k for k in S if k in rank0 and ncv.get(k,0)>0])
    e2=len([k for k in S if k in rank2 and ncv.get(k,0)>2])
    print('%sa1: rows=%4d rank2=%4d (%.1f%%)  Sha偶(rank0)=%.2f%%  Sha[2](rank2)=%d/%d' % (
        t, len(S), r2n, 100*r2n/len(S), 100*e0/max(1,len(S)-r2n), e2, r2n))

# 90 号口径的 nCv 超额只在 dim Sha[2]=2，检查是否再无 4
print()
print('global nCv dist:', dict(Counter(ncv.values())))
try:
    import matplotlib
    print('matplotlib', matplotlib.__version__)
except Exception as e:
    print('no matplotlib', e)
