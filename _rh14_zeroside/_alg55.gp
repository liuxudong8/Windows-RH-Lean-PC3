\p 200
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
D=[-55,-155,-184];
for(i=1,#D, d=D[i]; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); x=Q[1]; print("=== d=",d); print("  algdep4 = ",algdep(x,4))); 
quit;