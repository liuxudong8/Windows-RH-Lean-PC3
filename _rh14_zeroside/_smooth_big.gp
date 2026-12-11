default(parisize,1500000000);
default(parisizemax,3000000000);
\p 38
E=ellinit([1,-2,0,0,1]);
an=ellan(E,20000);
N=89;
sm(d)=my(M); M=ceil(sqrt(N)*abs(d)*6/log(10)/2/Pi*1.0); if(M>19000, M=19000); 2*sum(n=1,M, kronecker(d,n)*an[n]/n*exp(-2*Pi*n/(sqrt(N)*abs(d))));
print("calib D=-8  smooth=",sm(-8),"  lfun=",lfun(lfuntwist(lfuncreate(E),-8),1));
print("calib D=-7  smooth=",sm(-7),"  lfun=",lfun(lfuntwist(lfuncreate(E),-7),1));
DD=[-1147,-1432,-1603,-1059,-91];
for(i=1,#DD, d=DD[i]; print(d,"  smooth=",sm(d),"  lfun=",lfun(lfuntwist(lfuncreate(E),d),1)));
quit;