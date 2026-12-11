default(parisize,800000000);
default(parisizemax,3000000000);
\p 38
E1=ellinit([0,1,1,0,0]); t1=ellinit(elltwist(E1,-7));
A=lfun(lfuncreate(t1),1); B=lfun(lfuntwist(lfuncreate(E1),-7),1);
print("43a1 twist-curve L=",A,"  lfuntwist=",B,"  ratio=",A/B);
E2=ellinit([1,-2,0,0,1]); t2=ellinit(elltwist(E2,-8));
C=lfun(lfuncreate(t2),1); D2=lfun(lfuntwist(lfuncreate(E2),-8),1);
print("89a1 twist-curve L=",C,"  lfuntwist=",D2,"  ratio=",C/D2);
k1=0.99708159382638347685177490323123430876; k2=0.82820337995129544005329131763518992342;
print("k1/k2=",k1/k2,"  1/k1=",1/k1,"  1/k2=",1/k2,"  2k2=",2*k2,"  3k2=",3*k2,"  4k2=",4*k2,"  2k1=",2*k1);
print("p1=",lfun(lfuntwist(lfuncreate(E1),-7),1),"  Om1=",E1.omega[1],"  |D|^.5=",sqrt(7));
quit;