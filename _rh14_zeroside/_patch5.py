import os

DST = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd6.lean"
src5 = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd5.lean"
s = open(src5, encoding="utf-8").read()

OLD = '''  map_smul' r x := by
    simp only [map_smul, smul_add, smul_neg, RingHom.id_apply]
    abel'''
NEW = '''  map_smul' r x := by
    simp only [map_smul, smul_add, RingHom.id_apply, smul_smul,
      neg_smul, neg_one_mul, one_mul, mul_neg, mul_one]
    abel'''
assert OLD in s
s2 = s.replace(OLD, NEW, 1)
open(DST, "w", encoding="utf-8").write(s2)
print("ok")
