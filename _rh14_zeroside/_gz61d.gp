E = ellinit([1,0,0,-2,1]);
P = ellheegner(E);
print("P=", P);
print("2P=", ellmul(E,P,2));
print("3P=", ellmul(E,P,3));
print("h=", ellheight(E,P));
print("ellrank=", ellrank(E));
quit;