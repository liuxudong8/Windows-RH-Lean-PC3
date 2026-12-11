default(parisize,600000000);
default(parisizemax,2000000000);
\p 30
E=ellinit([1,-2,0,0,1]);
s=readstr("_c84w_dlist.txt");
n=#s; i=1; t0=getwalltime();
while(i<=n, d=eval(s[i]); Tw=ellminimalmodel(ellinit(elltwist(E,d))); g=ellglobalred(Tw); print(d,"|",g[3]); i++);
print("# DONE n=",n," ms=",getwalltime()-t0);
quit;