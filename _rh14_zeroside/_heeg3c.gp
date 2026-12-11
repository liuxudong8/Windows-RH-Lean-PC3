E=ellinit([0,1,1,0,0]); an=ellan(E,1200); B=[13,99,159,73];
for(j=1,4, b=B[j]; tau=(-b+I*sqrt(3))/86; q=exp(2*Pi*I*tau); S=sum(n=1,1200,an[n]/n*q^n); y=ellztopoint(E,S); print("b=",b," -> ",y));
quit;
