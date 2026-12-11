default(parisize,1500000000);
default(parisizemax,3000000000);
\p 38
E=ellinit([1,-2,0,0,1]);
D=[-4,-8,-11,-67,-20,-40,-88,-91,-123,-187,-235,-403,-427,-107,-139,-283,-307,-331,-643,-907,-39,-55,-68,-84,-136,-168,-195,-203,-228,-259,-292,-312,-340,-355,-372,-388,-435,-532,-555,-568,-627,-667,-708,-723,-1435,-1555,-47,-79,-131,-179,-227,-347,-443,-523,-619,-691,-947,-1051,-1123,-1723,-1867,-2203,-87,-212,-247,-339,-411,-424,-436,-628,-835,-843,-856,-1048,-1059,-1108,-1147,-1267,-1315,-1432,-1563,-1603,-1963,-2227,-2443,-2563];
print("d  tam  tors  OmTw  L  Sha  sqrt  sq?");
for(i=1,#D, d=D[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); g=ellglobalred(Tw); tam=g[3]; Om=Tw.omega[1]*if(Tw.disc>0,2,1); tor=elltors(Tw)[1]; Lv=lfun(lfuncreate(Tw),1); if(abs(Lv)<1e-25, print(d,"  ZERO w=",ellrootno(Tw)," tam=",tam), sha=Lv*tor^2/(Om*tam); rt=sqrt(sha); print(d,"  ",tam,"  ",tor,"  ",Om,"  ",Lv,"  ",sha,"  ",rt,"  ",if(abs(rt-round(rt))<1e-25,"INT","no"))));
quit;