import ast, mpmath as mp
from sympy import kronecker_symbol
mp.mp.dps=60
an=ast.literal_eval(open(r"C:\proj2\_rh14_zeroside\_a61.txt").read().strip())
def L1(d, M=3500):
    c=mp.mpf(1)/(mp.sqrt(mp.mpf(61))*abs(d))
    s=mp.mpf(0)
    for n in range(1,min(M,len(an))+1):
        k=kronecker_symbol(d,n)
        if k==0: continue
        s+=k*mp.mpf(an[n-1])/n*mp.e**(-2*mp.pi*n*c)
    return 2*s
print("check d=-3:", mp.nstr(L1(-3),30))
print("check d=-4:", mp.nstr(L1(-4),30))
print("ratio:", mp.nstr(L1(-3)/L1(-4),20), " 2/sqrt3=", mp.nstr(2/mp.sqrt(3),20))
for d in [-3,-4,-7,-8,-11,-15,-19,-20,-23,-24]:
    l=L1(d)
    print(d, mp.nstr(l,25), mp.nstr(mp.sqrt(abs(d))*l,25))
