default(parisize,600000000);
default(parisizemax,2600000000);
\p 30
E=ellinit([0,0,1,-1,0]);
Lc=lfuncreate(E);
v=[-40,-120,-136,-152,-232,-280,-3,-4]; i=1;
while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); L=lfun(lfuntwist(Lc,d),1); print(d,"|",gg[3],"|",Om,"|",L,"|",L/Om,"|",(L/Om)/gg[3],"|",elltors(Tw)[1],"|",gg[1]); i++);
quit;
