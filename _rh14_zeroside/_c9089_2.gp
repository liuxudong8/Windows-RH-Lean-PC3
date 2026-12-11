default(parisize,600000000);
default(parisizemax,2000000000);
E=ellinit([1,-2,0,0,1]);
NC=89;
n=0; d=-1251;
while(d>=-2500, if(isfundamental(d)&&kronecker(d,NC)==1, T=ellminimalmodel(ellinit(elltwist(E,d))); print(d,"|",#ell2cover(T)); n++); d--);
print("# DONE n=",n);
quit;
