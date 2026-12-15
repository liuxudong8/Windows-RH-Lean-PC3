# -*- coding: utf-8 -*-
"""定位"2"：逐行打印 L、Omega(E^d)、tam、tors，看 L/Omega 与 tam*c^2 的比值"""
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


c = {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-') and f[1].isdigit():
            c.setdefault(int(f[0]), int(f[1]))
t = {}
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
        t[int(f[0])] = int(f[1])

# 每档 tam 挑两个 c 最小的行（数值最稳）
sel = {}
for d, tam in t.items():
    if c.get(d, 0) > 0:
        sel.setdefault(tam, []).append((c[d], d))
picked = []
for tam in sorted(sel):
    for cc, d in sorted(sel[tam])[:2]:
        picked.append(d)
print('picked', [(d, c[d], t[d]) for d in picked])

lines = ['\\p 38', 'E=ellinit([0,1,1,0,0]); Om=E.omega[1]*if(E.disc>0,2,1);',
         'print("# OmE=",Om," discE=",E.disc);',
         'v=[%s]; i=1;' % ','.join(str(x) for x in picked)]
lines.append('while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); g=ellglobalred(Tw); OmD=Tw.omega[1]*if(Tw.disc>0,2,1); L=lfun(lfuntwist(lfuncreate(E),d),1); print(d,"|",g[3],"|",OmD,"|",L,"|",L/OmD,"|",(L/OmD)/g[3],"|",elltors(Tw)[1],"|",Tw.disc>0); i++);')
lines.append('quit;')
open(B + r'\_probe87b.gp', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

r = subprocess.run([GP, '-q', '-f', '_probe87b.gp'], cwd=B, capture_output=True, text=True, timeout=1200)
out = r.stdout
print(out)
if r.stderr.strip():
    print('ERR', r.stderr[:600])
open(B + r'\_probe87b.res', 'w', encoding='utf-8').write(out)

print('\n%8s %3s %4s %3s %2s  %-24s %-24s %-16s' % ('d', 'c', 'tam', 'k', 't2', 'L/OmD', 'L/OmD/tam', 'c*c'))
for ln in out.strip().splitlines():
    if ln.startswith('#') or '|' not in ln:
        continue
    f = ln.split('|')
    d = int(f[0]); tam = int(f[1]); om = float(f[2]); L = float(f[3])
    ratio = float(f[4]); q = float(f[5])
    cc = c.get(d, 0)
    print('%8d %3d %4d %3d %3s  %-24.16g %-24.16g %d' %
          (d, cc, tam, v2(tam), f[6].strip(), ratio, q, cc * cc))
