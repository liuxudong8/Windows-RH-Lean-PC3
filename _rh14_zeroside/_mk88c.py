# -*- coding: utf-8 -*-
"""88c：43a1 / 89a1 用 87 号 kappa-free 口径重跑 1e4，供两格模型三曲线对照"""
B = r'C:\proj2\_rh14_zeroside'

tmpl = """default(parisize,600000000);
default(parisizemax,2000000000);
E=%s;
Lc=lfuncreate(E);
n=0; t0=getwalltime(); d=%d;
while(d>=%d, if(isfundamental(d)&&kronecker(d,%d)==1, n++; L=lfun(lfuntwist(Lc,d),1); if(abs(L)<1e-20, print(d,"|0|0|0|L0"), Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); q=L/Om; tam=gg[3]; s=q/tam; c=round(sqrt(abs(q))); cs=round(sqrt(abs(s))); print(d,"|",c,"|",tam,"|",cs,"|",Str(exponent(abs(q-c*c))),",",Str(exponent(abs(s-cs*cs))))); if(n%%50==0, print("# n=",n," d=",d," s=",(getwalltime()-t0)/1000))); d--);
print("# DONE n=",n," s=",(getwalltime()-t0)/1000);
quit;
"""

curves = [('43', 'ellinit([0,1,1,0,0])', 43), ('89', 'ellinit([1,-2,0,0,1])', 89)]
lo = 3
bounds = []
for i in range(8):
    bounds.append((lo, lo + 1249))
    lo += 1250
bounds[-1] = (bounds[-1][0], 10000)

for tag, E, N in curves:
    for j, (a, b) in enumerate(bounds, 1):
        fn = B + r'\_c88%s_%d.gp' % (tag, j)
        open(fn, 'w', encoding='utf-8').write(tmpl % (E, -a, -b, N))
print('written', len(curves) * len(bounds))