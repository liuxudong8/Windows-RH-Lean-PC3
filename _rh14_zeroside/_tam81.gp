default(parisize,1200000000);
default(parisizemax,3000000000);
\p 30
E=ellinit([1,-2,0,0,1]);
n=0; t0=getwalltime();
forstep(d=-4,-10000,-1, if(d%4==0||d%4==1, if(isfundamental(d)&&kronecker(d,89)==1, n++; Tw=ellminimalmodel(ellinit(elltwist(E,d))); g=ellglobalred(Tw); print(d,"|",g[3],"|",if(Tw.disc>0,2,1)); if(n%300==0, print("# n=",n," ms=",getwalltime()-t0)))));
print("# DONE n=",n," ms=",getwalltime()-t0);
quit;