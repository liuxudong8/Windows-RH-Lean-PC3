\p 60
E=ellinit([1,-2,0,0,1]);
print("cond=",ellglobalred(E)[1]," tors=",elltors(E)[1]," a1=",ellrootno(E));
an=ellan(E,4000); N=89; M=4000;
d=-4; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0 && (b-d)%2==0, bs=concat(bs,b))); print("bs=",bs);
b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); print("S=",S);
Q=ellztopoint(E,S); print("Q=",Q,"  type=",type(Q));
quit;
