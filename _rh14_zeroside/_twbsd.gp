default(parisize,800000000);
default(parisizemax,3000000000);
\p 38
E1=ellinit([0,1,1,0,0]);
for(i=1,1, T0=elltwist(E1,-7); T=ellminimalmodel(ellinit(T0)); g=ellglobalred(T); om=T.omega[1]*if(T.disc>0,2,1); Lv=lfun(lfuncreate(T),1); print("43a1 D=-7 : minDisc=",T.disc,"  comp=",if(T.disc>0,2,1),"  omegaBSD=",om,"  tors=",elltors(T)[1],"  Tam=",g[4],"  L=",Lv,"  L/omega=",Lv/om,"  OmegaE/sqrt7=",E1.omega[1]/sqrt(7),"  ratioOm=",(E1.omega[1]/sqrt(7))/om));
E2=ellinit([1,-2,0,0,1]);
for(i=1,1, T0=elltwist(E2,-8); T=ellminimalmodel(ellinit(T0)); g=ellglobalred(T); om=T.omega[1]*if(T.disc>0,2,1); Lv=lfun(lfuncreate(T),1); print("89a1 D=-8 : minDisc=",T.disc,"  comp=",if(T.disc>0,2,1),"  omegaBSD=",om,"  tors=",elltors(T)[1],"  Tam=",g[4],"  L=",Lv,"  L/omega=",Lv/om,"  OmegaE/sqrt8=",E2.omega[1]/sqrt(8),"  ratioOm=",(E2.omega[1]/sqrt(8))/om));
quit;