default(parisize,600000000);
default(parisizemax,2600000000);
\p 30
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
Lc=lfuncreate(E);
kap=0.82820337995129544005329131763518992342;
n=0; t0=getwalltime(); d=-32000;
while(d>=-40000, if(isfundamental(d)&&isprime(-d)&&kronecker(d,89)==1, n++; r=lfun(lfuntwist(Lc,d),1)*sqrt(abs(d))/Om; c=if(abs(r)<1e-20,0,round(sqrt(r/kap))); print(d,"|",c,"|",qfbclassno(d),"|",if(c>0,Str(exponent(r-kap*c^2)),"L0")); if(n%25==0, print("# n=",n," d=",d," s=",(getwalltime()-t0)/1000))); d--);
print("# DONE n=",n," s=",(getwalltime()-t0)/1000);
quit;