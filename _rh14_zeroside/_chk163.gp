E=ellinit([0,1,1,0,0]);
Q=[21,-99];
print("oncurve=",ellisoncurve(E,Q));
print("hQ=",ellheight(E,Q));
P=[0,0];
for(m=1,10, R=ellmul(E,P,m); print(m,"P=",R," h=",ellheight(E,R)));
print("2Q=",ellmul(E,Q,2));
print("h2Q=",ellheight(E,ellmul(E,Q,2)));
quit;
