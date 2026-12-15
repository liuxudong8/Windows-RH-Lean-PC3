# -*- coding: utf-8 -*-
"""91 号：933 行解析秩全量普查（20 进程）"""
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
bad = sorted([(t, d) for (t, d), m in D.items() if m == 0], key=lambda x: (x[0], -abs(x[1])))
print('rows', len(bad))

NSEG = 20
chunks = [bad[i::NSEG] for i in range(NSEG)]
HDR = """default(parisize,1500000000);
default(parisizemax,3500000000);
default(realprecision,50);
E37=ellinit([0,0,1,-1,0]);
E43=ellinit([0,1,1,0,0]);
E89=ellinit([1,-2,0,0,1]);
L37=lfuncreate(E37);
L43=lfuncreate(E43);
L89=lfuncreate(E89);
"""
procs = []
for i, ch in enumerate(chunks):
    gpf = B + r'\_c91_%d.gp' % i
    outf = B + r'\_c91_%d.res' % i
    body = ''.join('Lf=lfuntwist(L%s,%d); print("%s|%d|",lfunorderzero(Lf));\n' % (t, d, t, d) for t, d in ch)
    open(gpf, 'w', encoding='utf-8').write(HDR + body + "quit;\n")
    fo = open(outf, 'w')
    procs.append((subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=subprocess.DEVNULL, cwd=B), fo, outf))

t0 = time.time()
for p, fo, outf in procs:
    p.wait(); fo.close()
print('wall %.1f s' % (time.time() - t0))

res = {}
for p, fo, outf in procs:
    for line in open(outf, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: res[(q[0], int(q[1]))] = int(q[2])
            except: pass
print('got', len(res), 'of', len(bad))
print('解析秩分布 (933 行):', dict(sorted(Counter(res.values()).items())))
miss = [k for k in bad if k not in res]
print('missing', len(miss), miss[:10])
with open(B + r'\_c91_all.res', 'w', encoding='utf-8') as f:
    for (t, d), o in sorted(res.items()):
        f.write('%s|%d|%d\n' % (t, d, o))
# 按曲线
for t in ('37', '43', '89'):
    c = Counter(o for (tt, d), o in res.items() if tt == t)
    print('  %s: %s' % (t, dict(sorted(c.items()))))