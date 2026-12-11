default(parisize,600000000);
default(parisizemax,2600000000);
\p 30
E=ellinit([0,0,1,-1,0]);
Lc=lfuncreate(E);
n=0; t0=getwalltime(); d=-7501;
while(d>=-10000, if(isfundamental(d)&&kronecker(d,37)==1, n++; L=lfun(lfuntwist(Lc,d),1); if(abs(L)<1e-20, print(d,"|0|0|0|L0"), Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); q=L/Om; tam=gg[3]; s=q/tam; c=round(sqrt(abs(q))); cs=round(sqrt(abs(s))); print(d,"|",c,"|",tam,"|",cs,"|",Str(exponent(abs(q-c*c))),",",Str(exponent(abs(s-cs*cs))))); if(n%50==0, print("# n=",n," d=",d," s=",(getwalltime()-t0)/1000))); d--);
print("# DONE n=",n," s=",(getwalltime()-t0)/1000);
quit;
