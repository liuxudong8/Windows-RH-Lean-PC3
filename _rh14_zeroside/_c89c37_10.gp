default(parisize,400000000);
default(parisizemax,1500000000);
E=ellinit([0,0,1,-1,0]);
NC=37;
n=0; d=-22501;
while(d>=-25000, if(isfundamental(d)&&kronecker(d,NC)==1, n++; T=ellminimalmodel(ellinit(elltwist(E,d))); tt=elltors(T); w=ellrootno(T); print(d,"|",tt[1],"|",w); if(n%300==0, print("# n=",n))); d--);
print("# DONE n=",n);
quit;
