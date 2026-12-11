import ast, mpmath as mp
from sympy import kronecker_symbol
mp.mp.dps=50
an=ast.literal_eval(open(r"C:\proj2\_rh14_zeroside\_a61.txt").read().strip())
def L1(d,M=3800):
    c=mp.mpf(1)/(mp.sqrt(61)*abs(d)); s=mp.mpf(0)
    for n in range(1,min(M,len(an))+1):
        k=kronecker_symbol(d,n)
        if k==0: continue
        s+=k*mp.mpf(an[n-1])/n*mp.e**(-2*mp.pi*n*c)
    return 2*s
K=mp.sqrt(3)*L1(-3)
for d in [-127,-123,-103,-52,-107,-83,-47,-19,-88]:
    v=mp.sqrt(abs(d))*L1(d)/K
    print(d, mp.nstr(v,25), mp.nstr(mp.sqrt(abs(v)),15))
