# -*- coding: utf-8 -*-
"""89 号：逐行算 2-进与坏素数处的局部根号 / 局部 Tamagawa"""
B = r'C:\proj2\_rh14_zeroside'

tmpl = """default(parisize,300000000);
default(parisizemax,1200000000);
E=%s;
NC=%d;
n=0; t0=getwalltime(); d=%d;
while(d>=%d, if(isfundamental(d)&&kronecker(d,NC)==1, n++; Tw=ellminimalmodel(ellinit(elltwist(E,d))); e2=ellrootno(Tw,2); L2=elllocalred(Tw,2); fa=factor(abs(d)); det=""; nm=0; i=1; while(i<=matsize(fa)[1], p=fa[i,1]; ep=ellrootno(Tw,p); cp=elllocalred(Tw,p)[4]; if(ep<0, nm++); det=Str(det,p,":",ep,":",cp,","); i++); print(d,"|",e2,"|",L2[2],"|",L2[4],"|",nm,"|",det); if(n%%100==0, print("# n=",n," d=",d))); d--);
print("# DONE n=",n);
quit;
"""

curves = [('37', 'ellinit([0,0,1,-1,0])', 37, 16, 40000),
          ('43', 'ellinit([0,1,1,0,0])', 43, 8, 10000),
          ('89', 'ellinit([1,-2,0,0,1])', 89, 8, 10000)]

for tag, E, N, nseg, top in curves:
    step = top // nseg
    lo = 1
    for j in range(1, nseg + 1):
        a = lo
        b = min(lo + step - 1, top)
        lo = b + 1
        fn = B + r'\_c89%s_%d.gp' % (tag, j)
        open(fn, 'w', encoding='utf-8').write(tmpl % (E, N, -a, -b))
    print(tag, nseg, 'segments to', top)