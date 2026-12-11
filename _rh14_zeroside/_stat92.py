import os
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
rows = [l.strip().split('|') for l in open(os.path.join(B,'_c92_all.res'), encoding='utf-8') if l.strip()]
print('rows', len(rows))
print('rank/np:', dict(Counter('%s/%s' % (r[2], r[4]) for r in rows)))
ok = [r for r in rows if int(r[6]) >= 0]
print('valid', len(ok), 'm dist', dict(Counter(r[6] for r in ok)))
print('--- outliers (m != 1) ---')
for r in ok:
    if r[6] != '1':
        print('|'.join(r))
print('--- 2/1 and 0/0 by curve ---')
print('2/1:', dict(Counter(r[0] for r in rows if r[2]=='2' and r[4]=='1')))
print('0/0:', dict(Counter(r[0] for r in rows if r[2]=='0')))
import statistics
d21 = [abs(int(r[1])) for r in rows if r[2]=='2' and r[4]=='1']
d22 = [abs(int(r[1])) for r in rows if r[2]=='2' and r[4]=='2']
print('median |d|  2/1=%d   2/2=%d' % (statistics.median(d21), statistics.median(d22)))
