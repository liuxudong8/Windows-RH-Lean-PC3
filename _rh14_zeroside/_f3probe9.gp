ai = [0, 0, 95, -9025, -216600];
A = ellinit(ai, 7); print("ellinit(ai,7): type=", type(A), " card=", ellcard(A));
B = ellinit(ai*Mod(1,7)); print("ellinit(ai*Mod): type=", type(B), " len=", #B, " B=", B);
C = ellinit(ai, [7]); print("ellinit(ai,[7]): type=", type(C));
S = [-65, -360];
print("try ellmul on A: ", ellmul(A, S, 3));
