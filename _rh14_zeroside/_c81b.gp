default(parisize,1200000000);
default(parisizemax,3000000000);
\p 30
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
Lc=lfuncreate(E);
kap=0.82820337995129544005329131763518992342;
n=0; t0=getwalltime();
forstep(d=-4,-10000,-1, if(d%4==0||d%4==1, if(isfundamental(d)&&kronecker(d,89)==1, n++; r=lfun(lfuntwist(Lc,d),1)*sqrt(abs(d))/Om; c=if(abs(r)<1e-20,0,round(sqrt(r/kap))); print(d,"|",c,"|",qfbclassno(d),"|",if(c>0,Str(exponent(r-kap*c^2)),"L0")); if(n%100==0, print("# n=",n," d=",d," ms=",getwalltime()-t0)))));
print("# DONE n=",n," ms=",getwalltime()-t0);
quit;