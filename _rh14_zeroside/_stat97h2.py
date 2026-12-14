# -*- coding: utf-8 -*-
import io, os
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
rows = [l.strip().split('|') for l in io.open(os.path.join(B, '_c97h_all.res'), encoding='utf-8') if l.strip()]
ok = [r for r in rows if r[14] == 'OK']
for idx, name in ((11, 'b2'), (12, 'b7')):
    print(name, dict(Counter(r[idx] for r in ok)))
print('h3 first-draw values', dict(Counter(r[9].split(';')[0] for r in ok)))
print('h5 first-draw values', dict(Counter(r[10].split(';')[0] for r in ok)))
print('rows with any -1 in h3:', sum(1 for r in ok if '-1' in r[9]))
print('rows with any -1 in h5:', sum(1 for r in ok if '-1' in r[10]))
sk = [r for r in rows if r[14] == 'SKIP']
print('SKIP by tag', dict(Counter(r[0] for r in sk)))
print('SKIP where ellrank gave rank 2 but wrong #pts', sum(1 for r in sk if r[2] == '2'))
print('SKIP where ellrank rank != 2', sum(1 for r in sk if r[2] != '2'))
