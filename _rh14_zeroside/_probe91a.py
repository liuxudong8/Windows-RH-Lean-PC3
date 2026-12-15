# -*- coding: utf-8 -*-
"""91 号诊断：那 933 行到底是精度失败还是解析秩 >= 2"""
import os, glob, re, subprocess
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()

def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if re.match(r'_c88_', b): return '37'
    m = re.search(r'_c89[bc]?(\d\d)_', b); return m.group(1) if m else None

D, N = {}, {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = int(q[3])
            except: pass
for line in open(B + r'\_c90_all.res', encoding='utf-8'):
    q = line.strip().split('|')
    try: N[(q[0], int(q[1]))] = int(q[2])
    except: pass

bad = [(t, d) for (t, d), m in D.items() if m == 0]
print('zero-decode rows:', len(bad), Counter(t for t, _ in bad))
print('their nCv:', dict(Counter(N.get(k) for k in bad)))

sel = [k for k in bad if abs(k[1]) < 2000][:10] + [k for k in bad if abs(k[1]) > 30000][:4]
lines = ["default(parisize,800000000);", "default(parisizemax,2500000000);",
         "default(realprecision,60);",
         "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);",
         "L37=lfuncreate(E37);", "L43=lfuncreate(E43);", "L89=lfuncreate(E89);"]
for t, d in sel:
    lines.append('Lf=lfuntwist(L%s,%d); o=lfunorderzero(Lf); Lv=lfun(Lf,1); print("%s|%d|",o,"|",Lv);' % (t, d, t, d))
lines.append("quit;")
fn = B + r'\_probe91a.gp'
open(fn, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
r = subprocess.run([GP, '-q', '-f', fn], capture_output=True, text=True, cwd=B)
print('ERR', r.stderr[-300:])
print('\n%-4s %8s %5s %s' % ('cv', 'd', 'ord', 'L(1) @60 digits'))
for line in r.stdout.splitlines():
    if '|' not in line: continue
    q = line.strip().split('|')
    if len(q) < 4: continue
    print('%-4s %8s %5s %s' % (q[0], q[1], q[2], q[3][:60]))