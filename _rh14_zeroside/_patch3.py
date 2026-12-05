import os

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
DST = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd4.lean"

s = open(SRC, encoding="utf-8").read()
start = s.index("def straighten (δ")
end = s.index("lemma straighten_apply")
end2 = s.index("def step (δ")

NEW = '''def straighten (δ : g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) (i : ι) :
    g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V) where
  toFun x :=
    LinearMap.mulLeft R (rho c δ (e i))
        (δ (strip e c (Finset.univ.filter (· ≤ i)) x)) -
      rho c δ (LieAlgebra.ad R g (e i) (strip e c (Finset.univ.filter (· ≤ i)) x))
  map_add' x y := by
    simp only [map_add]
    abel
  map_smul' r x := by
    simp only [map_smul]
    module

lemma straighten_apply (δ : g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) (i : ι) (x m) :
    straighten e c δ i x m =
      rho c δ (e i) (δ (strip e c (Finset.univ.filter (· ≤ i)) x) m) +
      rho c δ ⁅strip e c (Finset.univ.filter (· ≤ i)) x, e i⁆ m := by
  rw [← lie_skew (strip e c (Finset.univ.filter (· ≤ i)) x), map_neg]
  simp [straighten, LinearMap.sub_apply, sub_eq_add_neg]

'''

s2 = s[:start] + NEW + s[end2:]
open(DST, "w", encoding="utf-8").write(s2)
print("wrote", DST, len(s2))
