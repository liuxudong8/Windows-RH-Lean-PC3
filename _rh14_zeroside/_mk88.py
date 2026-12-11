# -*- coding: utf-8 -*-
"""88 号：37a1 推到 4e4。生成 10 段 gp 脚本。"""
B = r'C:\proj2\_rh14_zeroside'
segs = []
lo = 10001
for i in range(1, 11):
    segs.append((i, -lo, -(lo + 2999)))
    lo += 3000

tmpl = """default(parisize,500000000);
default(parisizemax,1600000000);
E=ellinit([0,0,1,-1,0]);
Lc=lfuncreate(E);
n=0; t0=getwalltime(); d=%d;
while(d>=%d, if(isfundamental(d)&&kronecker(d,37)==1, n++; L=lfun(lfuntwist(Lc,d),1); if(abs(L)<1e-20, print(d,"|0|0|0|L0"), Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); q=L/Om; tam=gg[3]; s=q/tam; c=round(sqrt(abs(q))); cs=round(sqrt(abs(s))); print(d,"|",c,"|",tam,"|",cs,"|",Str(exponent(abs(q-c*c))),",",Str(exponent(abs(s-cs*cs))))); if(n%%50==0, print("# n=",n," d=",d," s=",(getwalltime()-t0)/1000))); d--);
print("# DONE n=",n," s=",(getwalltime()-t0)/1000);
quit;
"""

for i, a, b in segs:
    fn = B + r'\_c88_%d.gp' % i
    open(fn, 'w', encoding='utf-8').write(tmpl % (a, b))
    print(fn, a, b)