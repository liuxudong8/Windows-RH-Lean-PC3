default(parisize,800000000);
default(parisizemax,3000000000);
L=List();
forstep(d=-4,-3000,-4, if(isfundamental(d) && kronecker(d,89)==1, h=qfbclassno(d); if(h<=12, listput(L,[d,h]))));
forstep(d=-3,-3000,-4, if(isfundamental(d) && kronecker(d,89)==1, h=qfbclassno(d); if(h<=12, listput(L,[d,h]))));
print("count=",#L);
print(Vec(L));
quit;