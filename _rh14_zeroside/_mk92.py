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
by = {}
for t, d in bad:
    by.setdefault(t, []).append(d)
sel = []
for t in ('37', '43', '89'):
    lst = sorted(by[t], key=abs)
    k = len(lst)
    idx = [0, 1, k//3, k//3+1, 2*k//3, k-1]
    for i in idx:
        sel.append((t, lst[i]))
sel = sorted(set(sel), key=lambda x: (x[0], abs(x[1])))
print('sample', len(sel), Counter(t for t, _ in sel))

BASE = {'37': '[0,0,1,-1,0]', '43': '[0,1,1,0,0]', '89': '[1,-2,0,0,1]'}
def gpfile(t, d, fn):
    return ("default(parisize,2000000000);\ndefault(parisizemax,4000000000);\n"
            "default(realprecision,50);\nE=ellinit(%s);\nLc=lfuncreate(E);\n"
            "T=ellminimalmodel(ellinit(elltwist(E,%d)));\nR=ellrank(T,2);\npts=R[4];\n"
            "L2=lfun(lfuntwist(Lc,%d),1.0,2);\nOm=T.omega[1]*if(T.disc>0,2,1);\n"
            "tam=ellglobalred(T)[3];\nReg=matdet(ellheightmatrix(T,pts));\n"
            "sha=L2/(2*Om*Reg*tam);\nprint(\"%d|\",round(sqrt(sha)),\"|\",tam,\"|\",sqrt(sha)-\nround(sqrt(sha)),\"|\",R[1],R[2]);\nquit;\n" % (BASE[t], d, d, d))

procs = []
for i, (t, d) in enumerate(sel):
    gpf = B + r'\_c92_%d.gp' % i
    outf = B + r'\_c92_%d.res' % i
    open(gpf, 'w', encoding='utf-8').write(gpfile(t, d, i))
    fo = open(outf, 'w')
    procs.append((t, d, subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=subprocess.DEVNULL, cwd=B), fo, outf))

t0 = time.time()
res = []
for t, d, p, fo, outf in procs:
    try:
        p.wait(timeout=300)
    except Exception:
        p.kill(); p.wait()
    fo.close()
    txt = open(outf, encoding='utf-8', errors='ignore').read()
    lines = [l for l in txt.splitlines() if l.count('|') >= 3]
    if lines:
        q = lines[-1].strip().split('|')
        res.append((t, d, q[1], q[2], q[3], q[4]))
print('wall %.1f s' % (time.time() - t0))
print('%-3s %8s %4s %4s %14s %6s' % ('cv', 'd', 'm', 'tam', 'residual', 'r/s'))
for t, d, m, tam, resd, rs in res:
    print('%-3s %8d %4s %4s %14s %6s' % (t, d, m, tam, resd[:14], rs))
print('m distribution:', dict(Counter(x[2] for x in res)), 'of', len(sel))
