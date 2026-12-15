# -*- coding: utf-8 -*-
"""43a1：逐行极小模型验 C=C0*2^[8|d]，并验 Sha=L/Omega/tam 是否整平方"""
import subprocess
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


c, t = {}, {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-') and f[1].isdigit():
            c.setdefault(int(f[0]), int(f[1]))
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
        t[int(f[0])] = int(f[1])

pool = {0: [], 2: [], 3: []}
for d, tam in t.items():
    if c.get(d, 0) > 0 and v2(-d) in pool:
        pool[v2(-d)].append(d)
pick = []
for k in sorted(pool):
    lst = sorted(pool[k])
    pick += lst[:6] + lst[len(lst) // 2:len(lst) // 2 + 6] + lst[-6:]
print('取样 n=%d' % len(pick))

lines = ['default(parisize,600000000);', 'default(parisizemax,2600000000);', '\\p 30',
         'E=ellinit([0,1,1,0,0]);', 'Lc=lfuncreate(E);',
         'v=[%s]; i=1;' % ','.join(str(x) for x in pick)]
lines.append('while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); L=lfun(lfuntwist(Lc,d),1); C=Om*sqrt(abs(d)); s=(L/Om)/gg[3]; cs=round(sqrt(abs(s))); print(d,"|",gg[3],"|",C,"|",L/Om,"|",s,"|",Str(exponent(abs(s-cs*cs)))); i++);')
lines.append('quit;')
open(B + r'\_ver87.gp', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
r = subprocess.run([GP, '-q', '-f', '_ver87.gp'], cwd=B, capture_output=True, text=True, timeout=1200)
out = r.stdout
open(B + r'\_ver87.res', 'w', encoding='utf-8').write(out)
bad = 0
Cs = {0: [], 2: [], 3: []}
for ln in out.strip().splitlines():
    if '|' not in ln:
        continue
    f = ln.split('|')
    d = int(f[0])
    Cs[v2(-d)].append(float(f[2]))
    if int(f[5]) > -80:
        bad += 1
        print('NOT SQUARE:', ln)
for k in sorted(Cs):
    vals = set(round(x, 12) for x in Cs[k])
    print('v2=%d  n=%d  C 取值 = %s' % (k, len(Cs[k]), sorted(vals)[:3]))
print('Sha 非整平方行数 =', bad, '/', sum(len(v) for v in Cs.values()))
if r.stderr.strip() and 'Warning' not in r.stderr:
    print('ERR', r.stderr[:500])