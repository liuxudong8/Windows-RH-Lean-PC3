# -*- coding: utf-8 -*-
"""90 号：全量 ell2cover —— 独立于 L 值的 dim Sel2"""
import os, glob, re, subprocess, time
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()

tmpl = """default(parisize,600000000);
default(parisizemax,2000000000);
E=%s;
NC=%d;
n=0; d=%d;
while(d>=%d, if(isfundamental(d)&&kronecker(d,NC)==1, T=ellminimalmodel(ellinit(elltwist(E,d))); print(d,"|",#ell2cover(T)); n++); d--);
print("# DONE n=",n);
quit;
"""

curves = [('37', 'ellinit([0,0,1,-1,0])', 37, 16, 40000),
          ('43', 'ellinit([0,1,1,0,0])', 43, 8, 10000),
          ('89', 'ellinit([1,-2,0,0,1])', 89, 8, 10000)]

procs = []
for tag, E, N, nseg, top in curves:
    step = top // nseg
    lo = 1
    for j in range(1, nseg + 1):
        a = lo; b = min(lo + step - 1, top); lo = b + 1
        gpf = B + r'\_c90%s_%d.gp' % (tag, j)
        outf = B + r'\_c90%s_%d.res' % (tag, j)
        open(gpf, 'w', encoding='utf-8').write(tmpl % (E, N, -a, -b))
        fo = open(outf, 'w')
        procs.append((tag, subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=subprocess.DEVNULL, cwd=B), fo, outf))
print('launched', len(procs))
t0 = time.time()
for tag, p, fo, outf in procs:
    p.wait(); fo.close()
print('wall %.1f s' % (time.time() - t0))

merged = {}
tot = Counter()
for tag, p, fo, outf in procs:
    n = 0
    for line in open(outf, encoding='utf-8', errors='ignore'):
        line = line.strip()
        if not line or line.startswith('#'): continue
        q = line.split('|')
        try: merged[(tag, int(q[0]))] = int(q[1]); n += 1
        except: pass
    tot[tag] += n
print('rows', dict(tot), sum(tot.values()))
with open(B + r'\_c90_all.res', 'w', encoding='utf-8') as f:
    for (t, d), n in sorted(merged.items()):
        f.write('%s|%d|%d\n' % (t, d, n))

print('\nnCv 分布:', dict(Counter(merged.values())))