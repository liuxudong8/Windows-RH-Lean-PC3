\\ Heegner point descent for 61a1, cross-check D=-3 and D=-4
default(parisize, 1000000000);
default(realprecision, 38);

E = ellinit([1,0,0,-2,1]);
print("=== curve ===");
print("conductor = ", ellglobalred(E)[1]);
print("torsion   = ", elltors(E)[1]);
print("rank      = ", ellrank(E)[1]);

P = ellheegner(E);
print("");
print("=== ellheegner default ===");
print("P_default = ", P);
print("  on curve? ", ellisoncurve(E, P));
print("  height    = ", ellheight(E, P));

\\ multiples of the default point
print("");
print("=== multiples ===");
for(k=1, 6, print("  ", k, "P = ", ellmul(E, P, k)));

print("");
print("=== D=-3 ===");
P3 = ellheegner(E, -3);
print("P(-3) = ", P3);
if(type(P3) != "t_POL" && P3 != [0],
  print("  height = ", ellheight(E, P3));
  print("  vs 3P  = ", ellsub(E, P3, ellmul(E,P,3)));
  print("  vs -3P = ", elladd(E, P3, ellmul(E,P,3)));
);

print("");
print("=== D=-4 ===");
P4 = ellheegner(E, -4);
print("P(-4) = ", P4);
if(type(P4) != "t_POL" && P4 != [0],
  print("  height = ", ellheight(E, P4));
  print("  vs 2P  = ", ellsub(E, P4, ellmul(E,P,2)));
  print("  vs -2P = ", elladd(E, P4, ellmul(E,P,2)));
);

print("");
print("=== heights table ===");
print("  h(P)  = ", ellheight(E, P));
print("  h(2P) = ", ellheight(E, ellmul(E,P,2)));
print("  h(3P) = ", ellheight(E, ellmul(E,P,3)));

print("");
print("=== real period / L' ===");
print("  Omega = ", ellperiod(E)[1]);
print("  L'(1) = ", abs(lfun(E,1,1)));

quit;