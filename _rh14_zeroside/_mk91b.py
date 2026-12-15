# -*- coding: utf-8 -*-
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
    m = re.search(r'_c89[bc]?(\d\d)_', b)
    return m.group(1) if m else None

D = {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = int(q[3])
            except: pass
bad = [(t, d) for (t, d), m in D.items() if m == 0]
done = {}
for line in open(B + r'\_c91_all.res', encoding='utf-8'):
    q = line.strip().split('|')
    try: done[(q[0], int(q[1]))] = int(q[2])
    except: pass
miss = sorted([k for k in bad if k not in done], key=lambda x: abs(x[1]))
print('done', len(done), 'missing', len(miss))

NSEG = 6
chunks = [miss[i::NSEG] for i in range(NSEG)]
HDR = "default(parisize,800000000);\ndefault(parisizemax,2000000000);\ndefault(realprecision,40);\nE37=ellinit([0,0,1,-1,0]);\nE43=ellinit([0,1,1,0,0]);\nE89=ellinit([1,-2,0,0,1]);\nL37=lfuncreate(E37);\nL43=lfuncreate(E43);\nL89=lfuncreate(E89);\n"
procs = []
for i, ch in enumerate(chunks):
    gpf = B + r'\_c91b_%d.gp' % i
    outf = B + r'\_c91b_%d.res' % i
    errf = B + r'\_c91b_%d.err' % i
    body = ''.join('Lf=lfuntwist(L%s,%d); print("%s|%d|",lfunorderzero(Lf));\n' % (t, d, t, d) for t, d in ch)
    open(gpf, 'w', encoding='utf-8').write(HDR + body + "quit;\n")
    fo = open(outf, 'w'); fe = open(errf, 'w')
    procs.append((subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=fe, cwd=B), fo, fe, outf, errf))

t0 = time.time()
for p, fo, fe, outf, errf in procs:
    p.wait(); fo.close(); fe.close()
print('wall %.1f s' % (time.time() - t0))

new = {}
for p, fo, fe, outf, errf in procs:
    for line in open(outf, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: new[(q[0], int(q[1]))] = int(q[2])
            except: pass
print('new', len(new), dict(Counter(new.values())))
for p, fo, fe, outf, errf in procs:
    e = open(errf, encoding='utf-8', errors='ignore').read().strip()
    if e:
        print('ERR', os.path.basename(errf), [l for l in e.splitlines() if '***' in l][-2:])
merged = dict(done); merged.update(new)
print('total', len(merged), 'of', len(bad))
print('final order distribution:', dict(sorted(Counter(merged.values()).items())))
with open(B + r'\_c91_all.res', 'w', encoding='utf-8') as f:
    for (t, d), o in sorted(merged.items()):
        f.write('%s|%d|%d\n' % (t, d, o))
still = [k for k in bad if k not in merged]
print('still missing', len(still), still[:8])
