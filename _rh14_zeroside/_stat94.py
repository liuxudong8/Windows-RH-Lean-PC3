# -*- coding: utf-8 -*-
import os, math
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
rows = [l.strip().split('|') for l in open(os.path.join(B,'_c94_all.res'), encoding='utf-8') if l.strip()]
rows = [r for r in rows if len(r)==8]
print('rows', len(rows))
print('r/s/np:', dict(Counter('%s/%s/%s' % (r[1],r[2],r[3]) for r in rows)))
print('tors:', dict(Counter(r[5] for r in rows)))
ok = [r for r in rows if int(r[6]) >= 0]
print('decoded', len(ok), 'm dist', dict(Counter(r[6] for r in ok)))
print('--- outliers ---')
for r in ok:
    if r[6] != '1': print('|'.join(r))
worst = 0
for r in ok:
    try: worst = max(worst, abs(float(r[7].replace(' ',''))))
    except: pass
print('max |sha-m^2| = %.2e' % worst)

def wil(k,n,z=1.96):
    if n==0: return (0,0)
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))
n=len(ok); k=sum(1 for r in ok if int(r[6])>1)
lo,hi=wil(k,n)
print()
print('67a1 秩2 总 Sha 非平凡: %d/%d = %.2f%%  95%%CI [%.2f%%, %.2f%%]' % (k,n,100*k/n,100*lo,100*hi))
print('67a1 秩2 2-部 (nCv>2): 0/166 -> 上界 %.2f%% (Wilson) / %.2f%% (3/n)' % (100*max(lo,0),100*3/166))
