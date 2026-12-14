E0 = ellinit([0,0,1,-1,0]);
E = elltwist(E0,-95);
print("E = ", E);
E7 = ellinit([0,0,1,-1,0], 7);
print("E7 = ", E7);
print("elltwist over F7 : ", elltwist(E7,-95));
