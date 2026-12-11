\p 400
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
addpt(P1,P2)=my(l,nu,x3,y3); if(abs(P1[1]-P2[1])<1e-60, l=(3*P1[1]^2+2*P1[1])/(2*P1[2]+1), l=(P2[2]-P1[2])/(P2[1]-P1[1])); nu=P1[2]-l*P1[1]; x3=l^2-1-P1[1]-P2[1]; y3=-(l*x3+nu)-1; [x3,y3];
D=[-179,-104,-116,-151];
for(i=1,#D, d=D[i]; h=qfbclassno(d); bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; YY=Q[2]; p=algdep(XX,h); ht=0; for(j=0,h, ht=max(ht,abs(polcoeff(p,j)))); print("=== d=",d,"  h=",h,"  height=",ht); print("    poly=",p); v=vector(h+1); for(j=1,h, v[j]=XX^(j-1)); v[h+1]=YY; rel=lindep(v); r=polroots(p); T=0; for(j=1,h, xj=r[j]; yj=0; for(m=1,h, yj=yj+rel[m]*xj^(m-1)); yj=-yj/rel[h+1]; if(j==1, T=[xj,yj], T=addpt(T,[xj,yj]))); print("    trace=",T));
quit;