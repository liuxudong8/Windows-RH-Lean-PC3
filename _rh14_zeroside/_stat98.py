# -*- coding: utf-8 -*-
import io, os
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
rows = [l.strip().split('|') for l in io.open(os.path.join(B, '_c98_rank.res'), encoding='utf-8') if l.strip()]
print('rows', len(rows))
print('(r1,r2,s,npts) dist:', dict(Counter((r[2], r[3], r[4]) for r in rows)))
print('r2==2:', sum(1 for r in rows if r[3] == '2'))
print('r2>2:', sum(1 for r in rows if r[3] not in ('2',) and r[3] != '-9'))
