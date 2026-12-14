E0 = ellinit([0,1,1,-12,-21]);
for(i=1,2, d = [-22395,-17603][i]; E = ellinit(elltwist(E0,d)); cv = ell2cover(E); print("d=",d,"  nCv=",#cv,"  rank=",ellrank(E,2)[1], "  2-part of Sha dim=", #cv-2));
