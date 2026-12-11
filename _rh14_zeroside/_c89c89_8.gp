default(parisize,400000000);
default(parisizemax,1500000000);
E=ellinit([1,-2,0,0,1]);
NC=89;
n=0; d=-8751;
while(d>=-10000, if(isfundamental(d)&&kronecker(d,NC)==1, n++; T=ellminimalmodel(ellinit(elltwist(E,d))); tt=elltors(T); w=ellrootno(T); print(d,"|",tt[1],"|",w); if(n%300==0, print("# n=",n))); d--);
print("# DONE n=",n);
quit;
