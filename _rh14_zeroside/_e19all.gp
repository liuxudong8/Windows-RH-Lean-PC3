default(parisize, 4G);
default(parisizemax, 24G);
E = ellinit([0,-1,1,-120,-2183]);
print("p11=", ellpadicL(E,11,2,0));
print("p13=", ellpadicL(E,13,2,0));
print("p17=", ellpadicL(E,17,2,0));
print("p7=", ellpadicL(E,7,2,0));
quit
