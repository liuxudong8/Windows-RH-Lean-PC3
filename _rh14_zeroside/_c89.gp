\p 40
E=ellinit([1,-2,0,0,1]); L=lfuncreate(E);
D=[-4,-8,-11,-20,-39,-55,-88,-136,-168,-179];
M=[2,1,1,1,1,1,2,1,4,2];
r0=0;
for(i=1,#D, d=D[i]; v=lfun(lfuntwist(L,d),1); r=v*sqrt(abs(d)); if(i==2,r0=r); print(d,"  L=",v,"  r=",r));
print("--- ratios to d=-8 ---");
for(i=1,#D, d=D[i]; v=lfun(lfuntwist(L,d),1); r=v*sqrt(abs(d)); print(d,"  r/r(-8)=",r/r0,"  m^2=",M[i]^2,"  sqrt=",sqrt(r/r0)));
quit;
