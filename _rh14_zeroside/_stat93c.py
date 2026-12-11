import os, glob
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
# 37a1/43a1/89a1 rank0 层的 cs 分布（cs = round(sqrt(#Sha))）
D = {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    b = os.path.basename(fn); t = '43' if '_c8843' in b else ('89' if '_c8889' in b else '37')
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q = l.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = (int(q[3]), int(q[2]))
            except: pass
ords = {}
for l in open(os.path.join(B,'_c91_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 3:
        try: ords[(q[0], int(q[1]))] = int(q[2])
        except: pass
rank2 = set(k for k,v in ords.items() if v==2)
for t in ('37','43','89'):
    S = [(k,v) for k,v in D.items() if k[0]==t and k not in rank2 and v[0]>0]
    n = len(S); tot = sum(1 for k,v in S if v[0] >= 2)
    d2 = sum(1 for k,v in S if v[0] >= 2 and v[0] % 2 == 0)
    d3 = sum(1 for k,v in S if v[0] % 3 == 0)
    print('%sa1 rank0 n=%4d  #Sha>1: %4d (%5.2f%%)  2部: %4d (%5.2f%%)  3部: %4d (%5.2f%%)' % (
        t, n, tot, 100*tot/n, d2, 100*d2/n, d3, 100*d3/n))
print('cs dist 37a1:', dict(sorted(Counter(v[0] for k,v in D.items() if k[0]=='37' and k not in rank2 and v[0]>0).items())))
