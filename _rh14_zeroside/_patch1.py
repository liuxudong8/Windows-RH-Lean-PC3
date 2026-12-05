import io, os, re

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
DST = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd2.lean"

s = open(SRC, encoding="utf-8").read()

INST = '''/- 补丁 1：补上缺失的 Sub (g →ₗ[R] Module.End R (M ⊗ V))，逐点定义 -/
local instance instSubLinEnd :
    Sub (g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) where
  sub a b :=
    { toFun := fun x => a x - b x
      map_add' := by
        intro x y
        simp only [LinearMap.coe_mk, AddHom.coe_mk, map_add, sub_eq_add_neg]
        abel
      map_smul' := by
        intro r x
        simp only [LinearMap.coe_mk, AddHom.coe_mk, map_smul, sub_eq_add_neg, smul_sub]
        abel }

'''

MARK = "def straighten (δ"
assert s.count(MARK) == 1, s.count(MARK)
s2 = s.replace(MARK, INST + MARK, 1)
open(DST, "w", encoding="utf-8").write(s2)
print("wrote", DST, len(s2), "bytes; original", len(s), "delta", len(s2)-len(s))
