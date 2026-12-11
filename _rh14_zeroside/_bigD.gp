default(parisize,1500000000);
default(parisizemax,3000000000);
\p 38
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
kap=0.82820337995129544005329131763518992342;
DD=[-1147,-1432,-1603,-1059,-91,-708,-139,-307];
for(i=1,#DD, d=DD[i]; Tw=ellinit(elltwist(E,d)); Tw=ellminimalmodel(Tw); Lt=lfun(lfuncreate(Tw),1); Lf=lfun(lfuntwist(lfuncreate(E),d),1); print(d,"  cond=",ellglobalred(Tw)[1],"  L_twistcurve=",Lt,"  L_lfuntwist=",Lf,"  rho=",Lt*sqrt(abs(d))/Om,"  sq=",Lt*sqrt(abs(d))/Om/kap));
quit;