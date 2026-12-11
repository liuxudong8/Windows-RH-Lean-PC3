default(parisize,800000000);
default(parisizemax,2600000000);
\p 38
E=ellinit([0,1,1,0,0]);
Om=E.omega[1]*if(E.disc>0,2,1);
print("# OmE=",Om," discE=",E.disc);
v=[-9608,-9224,-9959,-9919,-9736,-9368,-9935,-9924,-9912,-7896,-4935,-6195];
Lc=lfuncreate(E);
i=1;
while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); g=ellglobalred(Tw); OmD=Tw.omega[1]*if(Tw.disc>0,2,1); L=lfun(lfuntwist(Lc,d),1); print(d,"|",g[3],"|",OmD,"|",L,"|",L/OmD,"|",(L/OmD)/g[3],"|",elltors(Tw)[1],"|",if(Tw.disc>0,1,0)); i++);
quit;