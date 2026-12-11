E=ellinit([0,1,1,0,0]); an=ellan(E,8000);
V=[[-3,[13,73,99,159]],[-8,[32,54,118,140]]];
for(i=1,2, d=V[i][1]; bs=V[i][2]; for(j=1,4, b=bs[j]; tau=(-b+I*sqrt(-d))/86; q=exp(2*Pi*I*tau); S=sum(n=1,8000,an[n]/n*q^n); print(d," b=",b," -> ",ellztopoint(E,S))));
quit;