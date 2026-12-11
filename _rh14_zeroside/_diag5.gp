default(parisize,500000000);
\p 30
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
Lc=lfuncreate(E);
n=0; t0=getwalltime();
forstep(d,-10003,-10009,-1, if(isfundamental(d)&&kronecker(d,89)==1, n++; print("HIT ",d); if(n>=2,break)));
print("n=",n," s=",(getwalltime()-t0)/1000);
quit;