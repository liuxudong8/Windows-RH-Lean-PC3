# -*- coding: utf-8 -*-
"""89c：逐行 elltors + 全域根号，检查 BSD 口径里的 |tors|^2"""
B = r'C:\proj2\_rh14_zeroside'

tmpl = """default(parisize,400000000);
default(parisizemax,1500000000);
E=%s;
NC=%d;
n=0; d=%d;
while(d>=%d, if(isfundamental(d)&&kronecker(d,NC)==1, n++; T=ellminimalmodel(ellinit(elltwist(E,d))); tt=elltors(T); w=ellrootno(T); print(d,"|",tt[1],"|",w); if(n%%300==0, print("# n=",n))); d--);
print("# DONE n=",n);
quit;
"""

curves = [('37', 'ellinit([0,0,1,-1,0])', 37, 16, 40000),
          ('43', 'ellinit([0,1,1,0,0])', 43, 8, 10000),
          ('89', 'ellinit([1,-2,0,0,1])', 89, 8, 10000)]

for tag, E, N, nseg, top in curves:
    step = top // nseg
    lo = 1
    for j in range(1, nseg + 1):
        a = lo
        b = min(lo + step - 1, top)
        lo = b + 1
        fn = B + r'\_c89c%s_%d.gp' % (tag, j)
        open(fn, 'w', encoding='utf-8').write(tmpl % (E, N, -a, -b))
    print(tag, nseg)