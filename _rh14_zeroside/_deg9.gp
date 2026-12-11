\p 30
D=[-55,-104,-116,-119,-151,-155,-159,-179,-184];
N=43;
for(i=1,#D, d=D[i]; nb=0; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, nb=nb+1)); print(d,"  h=",qfbclassno(d),"  2h=",2*qfbclassno(d),"  #b=",nb,"  |q|=",exp(-2*Pi*sqrt(-d)/(2*N))));
quit;