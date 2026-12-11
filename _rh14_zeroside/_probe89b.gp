default(parisize,400000000);
E=ellinit([0,0,1,-1,0]);
V=[-39972,-39971,-39963,-39956,-39988,-39967,-39959,-39927];
i=1;
while(i<=#V, d=V[i]; T=ellminimalmodel(ellinit(elltwist(E,d))); r=ellrank(T,2); print(d,"|",r[1],"|",r[2],"|",length(r[4])); i++);
quit;