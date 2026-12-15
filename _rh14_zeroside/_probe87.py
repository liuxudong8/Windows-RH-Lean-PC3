# -*- coding: utf-8 -*-
"""为 43a1 / 89a1 挑样本，生成 gp 探针：C = Omega(E^d)*sqrt|d| 是否按 v2(tam) 奇偶分裂"""
import random
from collections import defaultdict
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


def load(cfiles, tfile):
    c = {}
    for fn in cfiles:
        for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
            f = ln.strip().split('|')
            if len(f) == 4 and f[0].startswith('-') and f[1].isdigit():
                c.setdefault(int(f[0]), int(f[1]))
    t = {}
    for ln in open(B + '\\' + tfile, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            t[int(f[0])] = int(f[1])
    return c, t


random.seed(7)
jobs = [
    ('43a1', '[0,1,1,0,0]', ['_c86_1.res', '_c86_2.res', '_c86_3.res', '_c86_4.res'], '_tam86.res'),
    ('89a1', '[1,-2,0,0,1]', ['_c81b.res', '_c84w_clean.res'], '_tam81.res'),
]

lines = ['\\p 38']
for name, ainv, cf, tf in jobs:
    c, t = load(cf, tf)
    pool = defaultdict(list)
    for d, tam in t.items():
        if c.get(d, 0) > 0:
            pool[tam].append(d)
    lines.append('E=%s; Om=E.omega[1]*if(E.disc>0,2,1);' % ('ellinit(%s)' % ainv))
    lines.append('print("### %s  N=",ellconductor(E)," disc=",E.disc," om=",E.omega[1]," Om=",Om," tors=",elltors(E)[1]);' % name)
    picked = []
    for tam in sorted(pool):
        lst = sorted(pool[tam])
        sel = lst[:2] + lst[len(lst) // 2:len(lst) // 2 + 2] + lst[-2:]
        picked.extend(sel)
    v = '[' + ','.join(str(x) for x in picked) + ']'
    lines.append('v=%s; i=1; while(i<=#v, d=v[i]; Ed=ellinit(elltwist(E,d)); Omd=Ed.omega[1]*if(Ed.disc>0,2,1); print(d,"|",Omd*sqrt(abs(d)),"|",Omd*sqrt(abs(d))/Om,"|",Ed.disc>0); i++);' % v)
    lines.append('print("### end %s");' % name)
lines.append('quit;')
open(B + r'\_probe87.gp', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

r = subprocess.run([GP, '-q', '-f', '_probe87.gp'], cwd=B, capture_output=True, text=True, timeout=900)
out = r.stdout
print(out[:4000])
if r.stderr.strip():
    print('ERR', r.stderr[:800])
open(B + r'\_probe87.res', 'w', encoding='utf-8').write(out)