# -*- coding: utf-8 -*-
"""诊断 37a1 中 q=tam*Sha 不成平方的行"""
import glob, subprocess
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


rows = []
for fn in glob.glob(B + r'\_c87_*.res'):
    for ln in open(fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) != 5 or f[1] == '0':
            continue
        a, b = f[4].split(',')
        rows.append((int(f[0]), int(f[1]), int(f[2]), int(f[3]), max(int(a), int(b))))

bad = [r for r in rows if r[4] > -80]
print('rows', len(rows), 'bad', len(bad))
from collections import Counter
print('bad by v2(d):', Counter(min(v2(-r[0]), 4) for r in bad))
print('bad by v2(tam):', Counter(v2(r[2]) for r in bad))
print('sample bad:', bad[:8])

pick = [r[0] for r in bad[:6]] + [r[0] for r in rows if r[4] < -80][:2]
lines = ['default(parisize,600000000);', 'default(parisizemax,2600000000);', '\\p 30',
         'E=ellinit([0,0,1,-1,0]);', 'Lc=lfuncreate(E);',
         'v=[%s]; i=1;' % ','.join(str(x) for x in pick)]
lines.append('while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); L=lfun(lfuntwist(Lc,d),1); print(d,"|",gg[3],"|",Om,"|",L,"|",L/Om,"|",(L/Om)/gg[3],"|",elltors(Tw)[1],"|",gg[1]); i++);')
lines.append('quit;')
open(B + r'\_diag87.gp', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
r = subprocess.run([GP, '-q', '-f', '_diag87.gp'], cwd=B, capture_output=True, text=True, timeout=900)
print(r.stdout)
print(r.stderr[:500])
open(B + r'\_diag87.res', 'w', encoding='utf-8').write(r.stdout)