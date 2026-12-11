\p 60
E=ellinit([0,-1,1,0,0]);
print("N=",ellglobalred(E)[1]," w=",ellrootno(E)," rank=",ellrank(E,1)[1]," tors=",elltors(E)[1]);
G=ellgenerators(E)[1];
print("G=",G);
for(k=1,8, print("kG ",k," = ",ellmul(E,G,k)));
an=ellan(E,8000);
N=11; M=8000; d=-8;
bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b)));
print("bs=",bs);
for(j=1,#bs, b=bs[j]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); print("b=",b," Q=",ellztopoint(E,S)));
quit;