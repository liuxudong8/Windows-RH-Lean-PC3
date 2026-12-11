\p 60
E=ellinit([0,1,1,0,0]);
an=ellan(E,8000);
P=[0,0]; print("1P=",ellmul(E,P,1)," 2P=",ellmul(E,P,2)," -P=",ellmul(E,P,-1));
for(j=1,2, b=[32,54][j]; tau=(-b+I*sqrt(8))/86; q=exp(2*Pi*I*tau); S=sum(n=1,8000,an[n]/n*q^n); print("b=",b," S=",S," Q=",ellztopoint(E,S)));
quit;