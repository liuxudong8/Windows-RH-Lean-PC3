\p 200
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
addpt(P1,P2)=my(l,nu,x3,y3); if(abs(P1[1]-P2[1])<1e-40, l=(3*P1[1]^2+2*P1[1])/(2*P1[2]+1), l=(P2[2]-P1[2])/(P2[1]-P1[1])); nu=P1[2]-l*P1[1]; x3=l^2-1-P1[1]-P2[1]; y3=-(l*x3+nu)-1; [x3,y3];
D=[-104,-116,-119,-151,-159,-179];
for(i=1,#D, d=D[i]; h=qfbclassno(d); bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; YY=Q[2]; p=0; for(k=2,h, pp=algdep(XX,k); if(abs(subst(pp,x,XX))<1e-100, p=pp; break)); if(p==0, print("=== d=",d,"  h=",h,"  NO POLY"), k=poldegree(p); v=vector(k+1); for(j=1,k, v[j]=XX^(j-1)); v[k+1]=YY; rel=lindep(v); r=polroots(p); T=0; for(j=1,k, xj=r[j]; yj=0; for(m=1,k, yj=yj+rel[m]*xj^(m-1)); yj=-yj/rel[k+1]; if(j==1, T=[xj,yj], T=addpt(T,[xj,yj]))); print("=== d=",d,"  h=",h,"  deg=",k,"  poly=",p); print("    rel=",rel); print("    trace=",T)));
quit;