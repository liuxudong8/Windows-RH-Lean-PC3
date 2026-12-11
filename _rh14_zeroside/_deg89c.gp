default(parisize,1500000000);
default(parisizemax,3000000000);
\p 400
E=ellinit([1,-2,0,0,1]);
an=ellan(E,4000);
N=89; M=4000;
addpt(P1,P2)=my(l,nu,x3,y3); if(abs(P1[1]-P2[1])<1e-60, l=(3*P1[1]^2-4*P1[1]-P1[2])/(2*P1[2]+P1[1]); nu=(-P1[1]^3+2)/(2*P1[2]+P1[1]), l=(P2[2]-P1[2])/(P2[1]-P1[1]); nu=(P1[2]*P2[1]-P2[2]*P1[1])/(P2[1]-P1[1])); x3=l^2+l+2-P1[1]-P2[1]; y3=-(l+1)*x3-nu; [x3,y3];
idpt(T)=my(P,best,bd,dd); best=0; bd=1e10; for(k=1,40, P=ellmul(E,[1,0],k); dd=abs(T[1]-P[1])+abs(T[2]-P[2]); if(dd<bd, bd=dd; best=k); P=ellmul(E,[1,0],-k); dd=abs(T[1]-P[1])+abs(T[2]-P[2]); if(dd<bd, bd=dd; best=-k)); [best,bd];
one(d)=my(bs,b,tau,q,S,Q,XX,YY,h,p,hh,v,rel,r,T,xj,yj,kk,deg); bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0 && (b-d)%2==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; YY=Q[2]; h=qfbclassno(d); if(h==1, kk=idpt(Q); print(d,"  ",h,"  ",kk[1],"  ",kk[2],"  1  deg=1"); return(0)); p=algdep(XX,h); deg=poldegree(p); if(deg<h, print(d,"  ",h,"  -  -  LODEG deg=",deg); return(0)); hh=0; for(j=0,h, hh=max(hh,abs(polcoeff(p,j)))); v=vector(h+1); for(j=1,h, v[j]=XX^(j-1)); v[h+1]=YY; rel=lindep(v); if(abs(rel[h+1])<1e-20, print(d,"  ",h,"  -  -  NOY"); return(0)); r=polroots(p); T=0; for(j=1,h, xj=r[j]; yj=0; for(m=1,h, yj=yj+rel[m]*xj^(m-1)); yj=-yj/rel[h+1]; if(j==1, T=[xj,yj], T=addpt(T,[xj,yj]))); kk=idpt(T); print(d,"  ",h,"  ",kk[1],"  ",kk[2],"  ",hh,"  deg=",deg);
D=[-91,-123,-187,-235,-403,-427,-107,-139,-283,-307,-331,-643,-907,-39,-55,-68,-84,-136,-168,-195,-203,-228,-259,-292,-312,-340,-355,-372,-388,-435,-532,-555,-568,-627,-667,-708,-723,-1435,-1555,-47,-79,-131,-179,-227,-347,-443,-523,-619,-691,-947,-1051,-1123,-1723,-1867,-2203,-87,-212,-247,-339,-411,-424,-436,-628,-835,-843,-856,-1048,-1059,-1108,-1147,-1267,-1315,-1432,-1563,-1603,-1963,-2227,-2443,-2563];
print("d  h  k  resid  H  deg");
for(i=1,#D, d=D[i]; iferr(one(d), err, print(d,"  FAIL")));
quit;