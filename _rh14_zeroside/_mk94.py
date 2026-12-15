# -*- coding: utf-8 -*-
import os, glob, subprocess, time
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
rows = []
for fn in sorted(glob.glob(os.path.join(B,'_c93_s*.res'))):
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q = l.strip().split('|')
        if len(q)==6 and q[0].startswith('-') and q[1]=='2':
            rows.append(int(q[0]))
rows = sorted(set(rows), key=abs)
print('rank2 targets', len(rows), flush=True)

TPL = ('default(parisize,1200000000)\n'
       'default(parisizemax,2000000000)\n'
       'default(realprecision,50)\n'
       'E=ellinit([0,1,1,-12,-21])\n'
       'Lc=lfuncreate(E)\n'
       'T=ellminimalmodel(ellinit(elltwist(E,%(d)d)))\n'
       'R=ellrank(T,2)\n'
       'pts=R[4]\n'
       'np=if(type(pts)=="t_VEC",#pts,0)\n'
       'L2=lfun(lfuntwist(Lc,%(d)d),1.0,2)\n'
       'Om=T.omega[1]*if(T.disc>0,2,1)\n'
       'tam=ellglobalred(T)[3]\n'
       'to=#elltors(T)[1]\n'
       'Reg=if(np==R[1] && np>0,matdet(ellheightmatrix(T,pts)),-1)\n'
       'sha=if(Reg>0,L2*to*to/(2*Om*Reg*tam),-1)\n'
       'm=if(sha>0,round(sqrt(sha)),-1)\n'
       'print("%(d)d|",R[1],"|",R[2],"|",np,"|",tam,"|",to,"|",m,"|",if(sha>0,sha-m*m,-1))\n'
       'quit\n')

OUT = os.path.join(B,'_c94_all.res')
if os.path.exists(OUT): os.remove(OUT)
W = 10
def launch(d):
    tag = str(abs(d))
    gpf = os.path.join(B,'_c94_%s.gp'%tag); outf = os.path.join(B,'_c94_%s.out'%tag); errf = os.path.join(B,'_c94_%s.err'%tag)
    open(gpf,'w',encoding='utf-8').write(TPL % {'d':d})
    fo=open(outf,'w'); fe=open(errf,'w')
    p=subprocess.Popen([GP,'-q','-f',gpf],stdout=fo,stderr=fe,cwd=B)
    return [d,p,fo,fe,outf,errf,time.time()]

queue=list(rows); running=[]; fo_out=open(OUT,'a',encoding='utf-8'); done=0; t0=time.time()
while queue or running:
    while queue and len(running)<W: running.append(launch(queue.pop(0)))
    time.sleep(0.4)
    for job in running[:]:
        d,p,fo,fe,outf,errf,ts=job
        fin=p.poll() is not None
        if not fin and time.time()-ts>700:
            p.kill(); p.wait(); fin=True
        if not fin: continue
        fo.close(); fe.close()
        txt=open(outf,encoding='utf-8',errors='ignore').read()
        lines=[l for l in txt.splitlines() if l.count('|')==7]
        row=lines[-1].strip() if lines else '%d|-9|-9|0|0|0|-1|-1'%d
        fo_out.write(row+'\n'); fo_out.flush()
        running.remove(job); done+=1
        if done%20==0: print('  %d/%d  %.0fs'%(done,len(rows),time.time()-t0), flush=True)
fo_out.close()
print('ALL DONE %d rows %.0fs'%(done,time.time()-t0), flush=True)
