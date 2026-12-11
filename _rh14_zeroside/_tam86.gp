default(parisize,600000000);
default(parisizemax,2600000000);
\p 30
E=ellinit([0,1,1,0,0]);
s=readstr("_c86_dlist.txt");
i=1; t0=getwalltime();
while(i<=#s, d=eval(s[i]); Tw=ellminimalmodel(ellinit(elltwist(E,d))); g=ellglobalred(Tw); print(d,"|",g[3]); i++);
print("# DONE n=",#s," ms=",(getwalltime()-t0));
quit;