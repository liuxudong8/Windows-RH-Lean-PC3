# -*- coding: utf-8 -*-
import io, os
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
def F(s):
    try: return float(s.replace(' ','').replace('E','e'))
    except: return 0.0
new = [l.strip().split('|') for l in io.open(os.path.join(B,'_c98_all.res'), encoding='utf-8') if l.strip()]
old = {(r[0], r[1]): r for r in (l.strip().split('|') for l in io.open(os.path.join(B,'_c97h_all.res'), encoding='utf-8') if l.strip())}
print('rows', len(new))
print('status', dict(Counter(r[14] for r in new)))
ok = [r for r in new if r[14]=='OK']
print('OK', len(ok), 'm dist', dict(sorted(Counter(int(r[6]) for r in ok).items())))
print('max |res|', max(abs(F(r[7])) for r in ok))
print('non-integral', sum(1 for r in ok if abs(F(r[7]))>0.01))
print('s dist', dict(Counter(r[13] for r in ok)))
diff = [r for r in new if (r[0],r[1]) in old and old[(r[0],r[1])][14] != r[14]]
print('status changed:', [(r[0], r[1], old[(r[0],r[1])][14], '->', r[14], 'm=' + r[6]) for r in diff])
md = [r for r in ok if int(r[6]) != int(old[(r[0],r[1])][6])]
print('m changed:', [(r[0],r[1], old[(r[0],r[1])][6], '->', r[6], 'gen=' + r[8]) for r in md])
escal = [r for r in ok if r[8] != old[(r[0],r[1])][8]]
print('draw count changed:', [(r[0],r[1], old[(r[0],r[1])][8], '->', r[8], r[9]) for r in escal])
print('sha=1 share', sum(1 for r in ok if int(r[6])==1), '/', len(ok))
print('parity: s==0 & m even:', [(r[0],r[1],r[6],r[13]) for r in ok if r[13]=='0' and int(r[6])%2==0])
print('parity: s!=0 & m odd:', [(r[0],r[1],r[6],r[13]) for r in ok if r[13]!='0' and int(r[6])%2==1])
