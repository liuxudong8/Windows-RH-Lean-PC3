import ast, mpmath as mp
from sympy import kronecker_symbol
mp.mp.dps=60
an=ast.literal_eval(open(r"C:\proj2\_rh14_zeroside\_a43.txt").read().strip())
def L1(d,M=6000):
    c=mp.mpf(1)/(mp.sqrt(43)*abs(d)); s=mp.mpf(0)
    for n in range(1,min(M,len(an))+1):
        k=kronecker_symbol(d,n)
        if k==0: continue
        s+=k*mp.mpf(an[n-1])/n*mp.e**(-2*mp.pi*n*c)
    return 2*s
K=mp.sqrt(3)*L1(-3)
print("K=",mp.nstr(K,32))
for d in [-19,-168,-184,-132,-115,-88,-148,-123,-163,-179]:
    l=L1(d); v=mp.sqrt(abs(d))*l/K
    print(d, mp.nstr(v,30), mp.nstr(mp.sqrt(abs(v)),20))
