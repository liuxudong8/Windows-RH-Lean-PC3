E=ellinit([0,1,1,0,0]); an=ellan(E,600);
tau=(1+I*sqrt(3))/2; q=exp(2*Pi*I*tau); S=sum(n=1,600,an[n]/n*q^n);
print("q=",q); print("S=",S); print("y=",ellztopoint(E,S));
quit;
