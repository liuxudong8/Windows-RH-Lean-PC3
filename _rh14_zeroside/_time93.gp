default(parisize,800000000)
default(parisizemax,1800000000)
E=ellinit([0,1,1,-12,-21])
Lc=lfuncreate(E);
n=0; t0=getwalltime(); d=-39999;
while(n<60, if(isfundamental(d)&&kronecker(d,67)==-1, n++; L=lfun(lfuntwist(Lc,d),1); Tw=ellminimalmodel(ellinit(elltwist(E,d))); c=#ell2cover(Tw); if(n%15==0,print("# n=",n," d=",d," t=",(getwalltime()-t0)/1000," L=",L," nCv=",c))); d--);
print("# DONE n=",n," total s=",(getwalltime()-t0)/1000);
quit
