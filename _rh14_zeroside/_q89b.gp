default(parisize,800000000);
default(parisizemax,3000000000);
\p 38
E=ellinit([1,-2,0,0,1]);
Om=E.omega[1]*if(E.disc>0,2,1);
Lc=lfuncreate(E);
r8=lfun(lfuntwist(Lc,-8),1)*sqrt(8)/Om;
print("OmegaBSD=",Om,"  rho(-8)=",r8);
DS=[-4,-8,-11,-20,-39,-55,-88,-136,-168,-179];
CG=[1,1,1,1,1,1,2,1,4,2];
for(i=1,#DS, d=DS[i]; v=lfun(lfuntwist(Lc,d),1)*sqrt(abs(d))/Om; print("D=",d,"  h=",qfbclassno(d),"  c_geo=",CG[i],"  rho=",v,"  ratio=",v/r8,"  ratio/c^2=",v/r8/CG[i]^2));
quit;