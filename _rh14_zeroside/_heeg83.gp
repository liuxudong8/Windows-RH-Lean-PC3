\p 60
E=ellinit([1,-2,0,2,-1]);
an=ellan(E,8000);
N=83; M=8000; P=[1,0];
for(k=1,8, print("kP ",k," = ",ellmul(E,P,k)));
D=[-8,-11];
for(i=1,#D, d=D[i]; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); print("=== d=",d," bs=",bs); for(j=1,#bs, b=bs[j]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); print("  b=",b," Q=",ellztopoint(E,S))));
quit;