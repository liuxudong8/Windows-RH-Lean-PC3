E=ellinit([0,1,1,0,0]);
an=ellan(E,8000);
d=-51;
for(k=1,4, b=[11,97,75,161][k]; tau=(-b+I*sqrt(-d))/86; q=exp(2*Pi*I*tau); S=sum(n=1,8000,an[n]/n*q^n); y=ellztopoint(E,S); print("b=",b," |q|=",abs(q)," -> ",y));
quit;