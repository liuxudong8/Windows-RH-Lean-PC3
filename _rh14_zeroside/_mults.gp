E=ellinit([0,1,1,0,0]); P=[0,0];
for(m=1,40, Q=ellmul(E,P,m); print(m," ",Q));
quit;