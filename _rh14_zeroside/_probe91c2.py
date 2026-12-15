# -*- coding: utf-8 -*-
"""91 号：解析秩测速 + 全量普查（合并）"""
import os, glob, re, subprocess, time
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

D = {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = int(q[3])
            except: pass
bad = [(t, d) for (t, d), m in D.items() if m == 0]
print('zero-decode rows', len(bad), Counter(t for t, _ in bad))

test = ([k for k in bad if abs(k[1]) < 2000][:2]
        + [k for k in bad if 10000 < abs(k[1]) < 15000][:2]
        + [k for k in bad if abs(k[1]) > 35000][:2])

HDR = ["default(parisize,1500000000);", "default(parisizemax,3500000000);",
       "default(realprecision,50);",
       "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);",
       "L37=lfuncreate(E37);", "L43=lfuncreate(E43);", "L89=lfuncreate(E89);"]

lines = list(HDR)
for t, d in test:
    lines.append('tt=getabstime(); Lf=lfuntwist(L%s,%d); o=lfunorderzero(Lf); print("%s|%d|",o,"|",getabstime()-tt);' % (t, d, t, d))
lines.append("quit;")
fn = B + r'\_probe91c.gp'
open(fn, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
t0 = time.time()
r = subprocess.run([GP, '-q', '-f', fn], capture_output=True, text=True, cwd=B)
print('timing wall %.1fs' % (time.time() - t0))
ms = []
for line in r.stdout.splitlines():
    if '|' in line and not line.strip().startswith('*'):
        q = line.strip().split('|')
        if len(q) >= 4:
            print('   %s d=%s ord=%s %sms' % (q[0], q[1], q[2], q[3]))
            ms.append(int(q[3]))
print('ERR', r.stderr[-200:])
if ms:
    print('median ms', sorted(ms)[len(ms)//2])