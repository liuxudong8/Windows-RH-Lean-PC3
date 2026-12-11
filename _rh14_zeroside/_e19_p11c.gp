default(parisize, 4G);
default(parisizemax, 40G);
E = ellinit([0,-1,1,-120,-2183]);
print("start p=11 n=1");
print(ellpadicL(E,11,1,0));
quit
