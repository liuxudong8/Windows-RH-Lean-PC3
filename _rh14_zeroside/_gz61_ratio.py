from decimal import Decimal, getcontext
getcontext().prec=80
omega=Decimal("6.1331931483945342109501160460435388216")
h=Decimal("0.079187731362041943636554519799767450798")
Lp=Decimal("0.48567365142658262511017135960073785231")
print("omega*h =", omega*h)
print("Lp1     =", Lp)
print("diff    =", omega*h-Lp)
print("Lp/omega=", Lp/omega)
