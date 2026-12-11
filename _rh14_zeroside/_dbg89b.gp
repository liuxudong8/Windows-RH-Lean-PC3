\p 60
E=ellinit([1,-2,0,0,1]);
an=ellan(E,4000); N=89; M=4000;
d=-4; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0 && (b-d)%2==0, bs=concat(bs,b)));
b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n);
Q=ellztopoint(E,S); XX=Q[1]; print("XX=",XX,"  typeXX=",type(XX));
print("test1"); print(algdep(XX,1));
print("test2"); print(algdep(XX+0.0*I,1));
quit;
