default(parisize,500000000);
\p 30
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
Lc=lfuncreate(E);
kap=0.82820337995129544005329131763518992342;
print("stage1 ok");
n=0; t0=getwalltime();
print("stage2 ok");
forstep(d,-10003,-10009,-1, print("d=",d));
print("stage3 ok");
quit;