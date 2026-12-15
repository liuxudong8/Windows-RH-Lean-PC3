# -*- coding: utf-8 -*-
"""生成并启动 37a1 四段采集（kappa-free：逐行极小模型求 Omega）"""
import subprocess, sys
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
segs = [(1, -3, -2500), (2, -2501, -5000), (3, -5001, -7500), (4, -7501, -10000)]

tmpl = """default(parisize,600000000);
default(parisizemax,2600000000);
\\p 30
E=ellinit([0,0,1,-1,0]);
Lc=lfuncreate(E);
n=0; t0=getwalltime(); d=%d;
while(d>=%d, if(isfundamental(d)&&kronecker(d,37)==1, n++; L=lfun(lfuntwist(Lc,d),1); if(abs(L)<1e-20, print(d,"|0|0|0|L0"), Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); q=L/Om; tam=gg[3]; s=q/tam; c=round(sqrt(abs(q))); cs=round(sqrt(abs(s))); print(d,"|",c,"|",tam,"|",cs,"|",Str(exponent(abs(q-c*c))),",",Str(exponent(abs(s-cs*cs))))); if(n%%50==0, print("# n=",n," d=",d," s=",(getwalltime()-t0)/1000))); d--);
print("# DONE n=",n," s=",(getwalltime()-t0)/1000);
quit;
"""
if len(sys.argv) > 1 and sys.argv[1] == 'check':
    open(B + r'\_c87_1.gp', 'w', encoding='utf-8').write(tmpl % (segs[0][1], segs[0][2]))
    print(open(B + r'\_c87_1.gp', encoding='utf-8').read())
    sys.exit()

procs = []
for i, a, b in segs:
    fn = B + r'\_c87_%d.gp' % i
    open(fn, 'w', encoding='utf-8').write(tmpl % (a, b))
    p = subprocess.Popen([GP, '-q', '-f', '_c87_%d.gp' % i], cwd=B,
                         stdout=open(B + r'\_c87_%d.res' % i, 'w', encoding='utf-8'),
                         stderr=subprocess.STDOUT)
    procs.append((i, p))
print('launched', [i for i, _ in procs])