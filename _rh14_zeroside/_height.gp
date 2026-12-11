\p 400
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
D=[-55,-155,-184,-179,-104,-116,-151,-119,-159];
for(i=1,#D, d=D[i]; h=qfbclassno(d); bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; p4=algdep(XX,4); h4=0; for(j=0,4, h4=max(h4,abs(polcoeff(p4,j)))); ph=algdep(XX,h); hh=0; for(j=0,h, hh=max(hh,abs(polcoeff(ph,j)))); print("d=",d,"  h=",h,"  H(k=4)=",h4,"  H(k=h)=",hh));
quit;