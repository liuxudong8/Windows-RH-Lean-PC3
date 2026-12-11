E=ellinit([0,1,1,0,0]);
Ds=[-3,-7,-8,-19,-163];
for(i=1,5, D=Ds[i]; Et=ellinit(elltwist(E,D)); L=lfun(lfuncreate(Et),1); Om=abs(Et.omega[1]); print(D,"  L(1)=",L,"  Om=",Om,"  L/Om=",L/Om));
quit;