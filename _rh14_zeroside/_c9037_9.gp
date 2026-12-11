default(parisize,600000000);
default(parisizemax,2000000000);
E=ellinit([0,0,1,-1,0]);
NC=37;
n=0; d=-20001;
while(d>=-22500, if(isfundamental(d)&&kronecker(d,NC)==1, T=ellminimalmodel(ellinit(elltwist(E,d))); print(d,"|",#ell2cover(T)); n++); d--);
print("# DONE n=",n);
quit;
