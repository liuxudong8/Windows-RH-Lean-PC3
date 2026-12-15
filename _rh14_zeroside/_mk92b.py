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
    for i in [0, 1, k//3, 2*k//3, k-1]:
        sel.append((t, lst[i]))
sel = sorted(set(sel), key=lambda x: (x[0], abs(x[1])))
print('sample', len(sel), Counter(t for t, _ in sel))

BASE = {'37': '[0,0,1,-1,0]', '43': '[0,1,1,0,0]', '89': '[1,-2,0,0,1]'}
TPL = ("default(parisize,1500000000)\n"
       "default(parisizemax,2500000000)\n"
       "default(realprecision,50)\n"
       "E=ellinit(%s)\n"
       "Lc=lfuncreate(E)\n"
       "T=ellminimalmodel(ellinit(elltwist(E,%d)))\n"
       "R=ellrank(T,2)\n"
       "pts=R[4]\n"
       "L2=lfun(lfuntwist(Lc,%d),1.0,2)\n"
       "Om=T.omega[1]*if(T.disc>0,2,1)\n"
       "tam=ellglobalred(T)[3]\n"
       "Reg=matdet(ellheightmatrix(T,pts))\n"
       "sha=L2/(2*Om*Reg*tam)\n"
       "print(\"%d|\",round(sqrt(sha)),\"|\",tam,\"|\",Reg,\"|\",R[1],\"|\",R[2])\n"
       "quit\n")

def run(batch):
    procs = []
    for t, d in batch:
        i = abs(d)
        gpf = B + r'\_c92_%s_%d.gp' % (t, i)
        outf = B + r'\_c92_%s_%d.res' % (t, i)
        errf = B + r'\_c92_%s_%d.err' % (t, i)
        open(gpf, 'w', encoding='utf-8').write(TPL % (BASE[t], d, d, d))
        fo = open(outf, 'w'); fe = open(errf, 'w')
        procs.append((t, d, subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=fe, cwd=B), fo, fe, outf, errf))
    out = []
    for t, d, p, fo, fe, outf, errf in procs:
        try: p.wait(timeout=600)
        except Exception:
            p.kill(); p.wait()
        fo.close(); fe.close()
        txt = open(outf, encoding='utf-8', errors='ignore').read()
        lines = [l for l in txt.splitlines() if l.count('|') >= 3]
        if lines:
            q = lines[-1].strip().split('|')
            out.append((t, d, q[1], q[2], q[3], q[4] + '/' + q[5]))
        else:
            e = open(errf, encoding='utf-8', errors='ignore').read()
            badl = [l for l in e.splitlines() if '***' in l][-1:]
            out.append((t, d, 'FAIL', '-', str(badl)[:60], '-'))
    return out

res = []
t0 = time.time()
for i in range(0, len(sel), 6):
    res += run(sel[i:i+6])
print('wall %.1f s' % (time.time() - t0))
print('%-3s %8s %4s %4s %6s %s' % ('cv', 'd', 'm', 'tam', 'r/s', 'note'))
for t, d, m, tam, extra, rs in res:
    print('%-3s %8d %4s %4s %6s %s' % (t, d, m, tam, rs, extra[:50]))
print('m distribution:', dict(Counter(x[2] for x in res)), 'of', len(sel))
