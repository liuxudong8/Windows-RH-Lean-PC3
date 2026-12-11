\p 60
E=ellinit([1,0,0,-2,1]);
an=ellan(E,8000);
N=61; M=8000; P=[1,0];
for(k=1,10, print("kP ",k," = ",ellmul(E,P,k)));
d=-88;
bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b)));
print("bs=",bs);
for(j=1,#bs, b=bs[j]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); lam=(conj(Q[2])-Q[2])/(conj(Q[1])-Q[1]); nu=Q[2]-lam*Q[1]; x3=lam^2+lam-Q[1]-conj(Q[1]); y3=-(lam+1)*x3-nu; print("b=",b," Q=",Q); print("   trace=",[x3,y3]));
quit;