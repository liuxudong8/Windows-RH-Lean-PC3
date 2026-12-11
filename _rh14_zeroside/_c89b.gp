default(parisize, 800000000);
default(parisizemax, 2000000000);
\p 40
E=ellinit([1,-2,0,0,1]); L=lfuncreate(E);
r8=lfun(lfuntwist(L,-8),1)*sqrt(8);
for(i=1,#[-179], d=-179; v=lfun(lfuntwist(L,d),1); r=v*sqrt(abs(d)); print(d,"  L=",v,"  r=",r,"  ratio=",r/r8,"  c=",sqrt(r/r8)));
quit;
