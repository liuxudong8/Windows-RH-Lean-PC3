default(parisize, 4G);
default(parisizemax, 24G);
E = ellinit([0,-1,1,-120,-2183]);
print("N=", E[14]?ellglobalred(E)[1]:0);
print("start p=5");
print(ellpadicL(E,5,3,0));
quit
