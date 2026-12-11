import os, math, glob, statistics
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
ncv, ords = {}, {}
for l in open(os.path.join(B,'_c90_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 3:
        try: ncv[(q[0], int(q[1]))] = int(q[2])
        except: pass
for l in open(os.path.join(B,'_c91_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 3:
        try: ords[(q[0], int(q[1]))] = int(q[2])
        except: pass
D = {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    b = os.path.basename(fn)
    t = '43' if '_c8843' in b else ('89' if '_c8889' in b else '37')
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q = l.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = int(q[3])
            except: pass
rank2 = set(k for k,v in ords.items() if v==2)
rank0 = set(D) - rank2

def wilson(k,n):
    p=k/n; z=1.96; den=1+z*z/n
    c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))

def nontriv(k):
    # rank0: dim Sha[2] = nCv ; rank2: dim Sha[2] = nCv - 2
    base = 2 if k in rank2 else 0
    return ncv.get(k,0) > base

print('=== 1. 全量密度（nCv > rank 判据）===')
for name, S, base in [('rank0（Sha 偶）', rank0, 0), ('rank2（Sha[2]≠0）', rank2, 2)]:
    n=len(S); e=sum(1 for k in S if ncv.get(k,0)>base)
    lo,hi = wilson(e,n)
    print('%-18s %4d / %4d = %7.4f%%  95%%CI [%.4f%%, %.4f%%]' % (name, e, n, 100*e/n, 100*lo, 100*hi))
e0=sum(1 for k in rank0 if ncv.get(k,0)>0); e2=sum(1 for k in rank2 if ncv.get(k,0)>2)
print('ratio = %.0f x' % ((e0/len(rank0))/(e2/len(rank2))))
print('rank2 nCv 超额分布 dim Sha[2]:', dict(Counter(ncv[k]-2 for k in rank2)))
print('rank0 nCv 分布  dim Sha[2]:', dict(Counter(ncv[k] for k in rank0)))

print()
print('=== 2. 与解码子样本的一致性 ===')
dec={}
for l in open(os.path.join(B,'_c92_all.res'), encoding='utf-8'):
    q=l.strip().split('|')
    if len(q)==8: dec[(q[0],int(q[1]))]=int(q[4])
solved=set(k for k,v in dec.items() if v==2)
uns=rank2-solved
print('solved %d  unsolved %d' % (len(solved), len(uns)))
print('solved   nCv>2: %d/%d' % (sum(1 for k in solved if ncv.get(k,0)>2), len(solved)))
print('unsolved nCv>2: %d/%d' % (sum(1 for k in uns if ncv.get(k,0)>2), len(uns)))
print('median |d| solved=%d unsolved=%d  rank0=%d' % (statistics.median(abs(k[1]) for k in solved),
      statistics.median(abs(k[1]) for k in uns), statistics.median(abs(k[1]) for k in rank0)))

print()
print('=== 3. |d| 十分位 ===')
def decmap(keys):
    ds=sorted(abs(k[1]) for k in keys); cuts=[ds[int(len(ds)*i/10)] for i in range(1,10)]
    return {k: sum(1 for c in cuts if abs(k[1])>c) for k in keys}
m0,m2=decmap(rank0),decmap(rank2)
print('bin  rank0区间        Sha偶率         rank2区间        Sha[2]率')
for b in range(10):
    k0=[k for k in rank0 if m0[k]==b]; k2=[k for k in rank2 if m2[k]==b]
    r0=100*sum(1 for k in k0 if ncv.get(k,0)>0)/len(k0); r2=100*sum(1 for k in k2 if ncv.get(k,0)>2)/len(k2)
    print('%d    %5d-%-6d  %6.2f%% (%4d)  %5d-%-6d %6.2f%% (%3d)' % (b,
        min(abs(k[1]) for k in k0), max(abs(k[1]) for k in k0), r0, len(k0),
        min(abs(k[1]) for k in k2), max(abs(k[1]) for k in k2), r2, len(k2)))
