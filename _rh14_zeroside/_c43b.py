import ast, mpmath as mp
from sympy import kronecker_symbol, factorint
mp.mp.dps=40
an=ast.literal_eval(open(r"C:\proj2\_rh14_zeroside\_a43.txt").read().strip())
N=43
def L1(d,M=4000):
    c=mp.mpf(1)/(mp.sqrt(N)*abs(d)); s=mp.mpf(0)
    for n in range(1,min(M,len(an))+1):
        k=kronecker_symbol(d,n)
        if k==0: continue
        s+=k*mp.mpf(an[n-1])/n*mp.e**(-2*mp.pi*n*c)
    return 2*s
K=mp.sqrt(3)*L1(-3)
def isfund(d):
    if d>=0: return False
    r=d%4
    if r==0: m=d//4; ok=(m%4 in (2,3))
    elif r==1: m=d; ok=True
    else: return False
    if not ok: return False
    return all(e==1 for e in factorint(abs(m)).values())
print("d | c2 | c | sqrt|c2|")
for d in range(-200,-2):
    if not isfund(d): continue
    w=-kronecker_symbol(d,-43)
    l=L1(d)
    val=mp.sqrt(abs(d))*l/K
    tag="" if w==1 else " [w=-1?]"
    if abs(val)<1e-6: tag=" [ZERO]"
    print(d, mp.nstr(val,10), mp.nstr(mp.sqrt(abs(val)),8), tag)
