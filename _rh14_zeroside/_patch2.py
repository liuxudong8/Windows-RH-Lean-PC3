import os

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
DST = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd3.lean"

s = open(SRC, encoding="utf-8").read()

OLD = '''def straighten (δ : g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) (i : ι) :
    g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V) :=
  (LinearMap.mulLeft R (rho c δ (e i)) ∘ₗ δ -
    rho c δ ∘ₗ (LieAlgebra.ad R g (e i))**(TMP)** ∘ₗ strip e c (Finset.univ.filter (· ≤ i))'''

# 原文第二行结尾是 ")" 后直接 " ∘ₗ strip ..."；用精确取原文片段
start = s.index("def straighten (δ")
end = s.index("lemma straighten_apply")
orig_block = s[start:end]
print("--- ORIGINAL BLOCK ---")
print(orig_block)

NEW = '''def straighten (δ : g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) (i : ι) :
    g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V) where
  toFun x :=
    LinearMap.mulLeft R (rho c δ (e i))
        (δ (strip e c (Finset.univ.filter (· ≤ i)) x)) -
      rho c δ (LieAlgebra.ad R g (e i) (strip e c (Finset.univ.filter (· ≤ i)) x))
  map_add' x y := by
    simp only [map_add, sub_eq_add_neg]
    abel
  map_smul' r x := by
    simp only [map_smul, sub_eq_add_neg, smul_add, smul_sub]
    abel

'''

s2 = s[:start] + NEW + s[end:]
open(DST, "w", encoding="utf-8").write(s2)
print("wrote", DST, len(s2))
