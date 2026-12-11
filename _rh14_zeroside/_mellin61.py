import ast, mpmath as mp
from sympy import kronecker_symbol
mp.mp.dps=60
raw=open(r"C:\proj2\_rh14_zeroside\_a61.txt").read().strip()
an=ast.literal_eval(raw)
print("n_an=",len(an))
def L1(d, M=3000):
    c=mp.mpf(1)/mp.sqrt(mp.mpf(61*abs(d)))
    s=mp.mpf(0)
    for n in range(1,min(M,len(an))+1):
        k=kronecker_symbol(d,n)
        if k==0: continue
        s+=k*an[n-1]/mp.mpf(n)*mp.e**(-2*mp.pi*n*c)
    return 2*s
for d in [-3,-4,-7,-8,-11,-15,-19,-20,-23,-24]:
    l=L1(d)
    print(d, mp.nstr(l,25), mp.nstr(mp.sqrt(abs(d))*l,25))
