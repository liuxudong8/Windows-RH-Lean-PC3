\p 120
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
D=[-55,-155,-184];
for(i=1,#D, d=D[i]; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); print("=== d=",d," bs=",bs); for(j=1,#bs, b=bs[j]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); print("  b=",b," Q=",ellztopoint(E,S))));
quit;