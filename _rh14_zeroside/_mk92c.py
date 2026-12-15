# -*- coding: utf-8 -*-
import os, glob, re, subprocess, time, sys
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
OUT = os.path.join(B, '_c92_all.res')
if os.path.exists(OUT): os.remove(OUT)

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
bad = sorted([(t, d) for (t, d), m in D.items() if m == 0], key=lambda x: (x[0], abs(x[1])))
print('targets', len(bad), dict(Counter(t for t, _ in bad)), flush=True)

BASE = {'37': '[0,0,1,-1,0]', '43': '[0,1,1,0,0]', '89': '[1,-2,0,0,1]'}
TPL = ("default(parisize,1200000000)\n"
       "default(parisizemax,2000000000)\n"
       "default(realprecision,50)\n"
       "E=ellinit(%s)\n"
       "Lc=lfuncreate(E)\n"
       "T=ellminimalmodel(ellinit(elltwist(E,%d)))\n"
       "R=ellrank(T,2)\n"
       "pts=R[4]\n"
       "np=if(type(pts)==\"t_VEC\",#pts,0)\n"
       "L2=lfun(lfuntwist(Lc,%d),1.0,2)\n"
       "Om=T.omega[1]*if(T.disc>0,2,1)\n"
       "tam=ellglobalred(T)[3]\n"
       "Reg=if(np==R[1] && np>0,matdet(ellheightmatrix(T,pts)),-1)\n"
       "sha=if(Reg>0,L2/(2*Om*Reg*tam),-1)\n"
       "m=if(sha>0,round(sqrt(sha)),-1)\n"
       "res=if(sha>0,sha-m^2,-1)\n"
       "print(\"%s|\",%d,\"|\",R[1],\"|\",R[2],\"|\",np,\"|\",tam,\"|\",m,\"|\",res)\n"
       "quit\n")

def launch(t, d):
    i = abs(d)
    gpf = os.path.join(B, '_c92r_%s_%d.gp' % (t, i))
    outf = os.path.join(B, '_c92r_%s_%d.out' % (t, i))
    errf = os.path.join(B, '_c92r_%s_%d.err' % (t, i))
    with open(gpf, 'w', encoding='utf-8') as f:
        f.write(TPL % (BASE[t], d, d, t, d))
    fo = open(outf, 'w'); fe = open(errf, 'w')
    p = subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=fe, cwd=B)
    return [t, d, p, fo, fe, outf, errf, time.time()]

W = 8
queue = list(bad); running = []; fo_out = open(OUT, 'a', encoding='utf-8')
done = 0; t0 = time.time()
while queue or running:
    while queue and len(running) < W:
        running.append(launch(*queue.pop(0)))
    time.sleep(0.4)
    for job in running[:]:
        t, d, p, fo, fe, outf, errf, ts = job
        fin = p.poll() is not None
        if not fin and time.time() - ts > 420:
            p.kill(); p.wait(); fin = True
        if not fin: continue
        fo.close(); fe.close()
        txt = open(outf, encoding='utf-8', errors='ignore').read()
        lines = [l for l in txt.splitlines() if l.count('|') == 7]
        row = lines[-1].strip() if lines else '%s|%d|-9|-9|0|0|-1|-1' % (t, d)
        fo_out.write(row + '\n'); fo_out.flush()
        running.remove(job); done += 1
        if done % 50 == 0:
            print('  %d/%d  %.0fs' % (done, len(bad), time.time() - t0), flush=True)
fo_out.close()
print('ALL DONE %d rows in %.0f s' % (done, time.time() - t0), flush=True)
rows = [l.strip().split('|') for l in open(OUT, encoding='utf-8') if l.strip()]
ok = [r for r in rows if int(r[6]) >= 0]
print('parsed', len(rows), 'with valid Reg', len(ok))
print('m dist (valid):', dict(Counter(r[6] for r in ok)))
print('rank/np match:', dict(Counter('%s/%s' % (r[2], r[4]) for r in rows)))
worst = max((abs(float(r[7])) for r in ok), default=0)
print('max |sha-m^2| =', worst)

