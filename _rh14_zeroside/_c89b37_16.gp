default(parisize,400000000);
default(parisizemax,1500000000);
E=ellinit([0,0,1,-1,0]);
NC=37;
n=0; d=-37501;
while(d>=-40000, if(isfundamental(d)&&kronecker(d,NC)==1, n++; T=ellminimalmodel(ellinit(elltwist(E,d))); r=ellrank(T,2); print(d,"|",r[1],"|",r[2]); if(n%200==0, print("# n=",n," d=",d))); d--);
print("# DONE n=",n);
quit;
