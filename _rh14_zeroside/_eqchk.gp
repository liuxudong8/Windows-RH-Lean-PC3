\p 400
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
D=[-55,-155,-184,-179,-104,-116,-151,-119,-159];
for(i=1,#D, d=D[i]; h=qfbclassno(d); bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; YY=Q[2]; p=algdep(XX,h); v=vector(h+1); for(j=1,h, v[j]=XX^(j-1)); v[h+1]=YY; rel=lindep(v); r=polroots(p); eq=0; for(j=1,h, xj=r[j]; yj=0; for(m=1,h, yj=yj+rel[m]*xj^(m-1)); yj=-yj/rel[h+1]; eq=max(eq,abs(yj^2+yj-(xj^3+xj^2)))); print("d=",d,"  h=",h,"  eq_resid=",eq));
quit;