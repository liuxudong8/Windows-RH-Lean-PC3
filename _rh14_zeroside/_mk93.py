# -*- coding: utf-8 -*-
import os, subprocess, time
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
HI = [-33000, -17000, -3000]      # 靠近 0
LO = [-39999, -24000, -10000]     # 远端
SUB, QUOTA = 4, 110

TPL = ('default(parisize,900000000)\n'
       'default(parisizemax,1800000000)\n'
       'E=ellinit([0,1,1,-12,-21])\n'
       'Lc=lfuncreate(E)\n'
       'n=0; t0=getwalltime(); d=%(a)d\n'
       'while(d>=%(b)d, if(n<%(q)d && isfundamental(d) && kronecker(d,67)==-1, n++; '
       'L=lfun(lfuntwist(Lc,d),1); '
       'Tw=ellminimalmodel(ellinit(elltwist(E,d))); '
       'cv=#ell2cover(Tw); '
       'if(abs(L)<1e-20, print(d,"|2|",cv,"|0|0|0"), '
       'gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); tam=gg[3]; '
       's=L/Om/tam; cs=round(sqrt(abs(s))); '
       'print(d,"|1|",cv,"|",cs,"|",tam,"|",Str(exponent(abs(s-cs*cs)))))); d--)\n'
       'print("# DONE n=",n," s=",(getwalltime()-t0)/1000)\n'
       'quit\n')

jobs = []
for ri in range(3):
    hi, lo = HI[ri], LO[ri]
    step = (hi - lo) // SUB
    for j in range(SUB):
        a = hi - j*step
        b = a - step + 1
        if b < lo: b = lo
        tag = 's%d%d' % (ri, j)
        gpf = os.path.join(B, '_c93_%s.gp' % tag)
        outf = os.path.join(B, '_c93_%s.res' % tag)
        errf = os.path.join(B, '_c93_%s.err' % tag)
        open(gpf, 'w', encoding='utf-8').write(TPL % {'a': a, 'b': b, 'q': QUOTA})
        fo = open(outf, 'w'); fe = open(errf, 'w')
        p = subprocess.Popen([GP, '-q', '-f', gpf], stdout=fo, stderr=fe, cwd=B)
        jobs.append((tag, p, fo, fe, outf, errf))
        print('launch', tag, a, b, flush=True)

t0 = time.time()
for tag, p, fo, fe, outf, errf in jobs:
    try: p.wait(timeout=5400)
    except Exception: p.kill(); p.wait()
    fo.close(); fe.close()
    txt = open(outf, encoding='utf-8', errors='ignore').read()
    rows = [l for l in txt.splitlines() if l.count('|') == 5]
    done = [l for l in txt.splitlines() if l.startswith('# DONE')]
    print('%s rows=%d %s' % (tag, len(rows), done[-1] if done else '(no DONE)'), flush=True)
print('ALL DONE %.0f s' % (time.time() - t0))
