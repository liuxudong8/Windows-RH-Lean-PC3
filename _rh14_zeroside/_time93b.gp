default(parisize,900000000)
default(parisizemax,1800000000)
E=ellinit([0,1,1,-12,-21])
Lc=lfuncreate(E)
n=0; t0=getwalltime(); d=-4750
while(d>=-2999, if(n<8 && isfundamental(d) && kronecker(d,67)==-1, n++; L=lfun(lfuntwist(Lc,d),1); Tw=ellminimalmodel(ellinit(elltwist(E,d))); cv=#ell2cover(Tw); if(abs(L)<1e-20, print(d,"|2|",cv,"|0|0|0"), gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); tam=gg[3]; s=L/Om/tam; cs=round(sqrt(abs(s))); print(d,"|1|",cv,"|",cs,"|",tam,"|",Str(exponent(abs(s-cs*cs)))); print("# t=",(getwalltime()-t0)/1000))); d--)
print("# DONE n=",n," s=",(getwalltime()-t0)/1000)
quit
