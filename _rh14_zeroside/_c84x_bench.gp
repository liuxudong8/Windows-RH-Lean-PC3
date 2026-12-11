default(parisize,1200000000);
default(parisizemax,3000000000);
\p 30
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
Lc=lfuncreate(E);
kap=0.82820337995129544005329131763518992342;
n=0; t0=getwalltime();
forstep(d=-39000,-39999,-1, if(isfundamental(d)&&kronecker(d,89)==1, n++; t1=getwalltime(); r=lfun(lfuntwist(Lc,d),1)*sqrt(abs(d))/Om; c=if(abs(r)<1e-20,0,round(sqrt(r/kap))); print("BENCH ",d,"|",c,"|ms=",getwalltime()-t1); if(n>=4,break)));
print("# benchn=",n," total=",getwalltime()-t0);
quit;