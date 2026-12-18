import BSD.MWRankBridge
namespace Probe10
open BSD.MordellWeil BSD.TwoTorsionQuotient
open scoped TensorProduct nonZeroDivisors

variable {M : Type*} [AddCommGroup M] [Module ℤ M]

noncomputable def span2 (P Q : M) : (Fin 2 → ℤ) →ₗ[ℤ] M :=
  (LinearMap.toSpanSingleton ℤ M P).comp (LinearMap.proj (R := ℤ) (φ := fun _ => ℤ) 0) +
    (LinearMap.toSpanSingleton ℤ M Q).comp (LinearMap.proj (R := ℤ) (φ := fun _ => ℤ) 1)

example (P Q : M) (v : Fin 2 → ℤ) : span2 P Q v = v 0 • P + v 1 • Q := by
  simp [span2]

def Indep (P Q : M) : Prop := ∀ v : Fin 2 → ℤ, span2 P Q v = 0 → v = 0

theorem two_le_rank_of_indep (P Q : M) (h : Indep P Q) : (2 : Cardinal) ≤ Module.rank ℤ M := by
  refine (Module.le_rank_iff_exists_linearMap (R := ℤ) (M := M) (n := 2)).mpr ⟨span2 P Q, ?_⟩
  intro v w hvw
  have h0 : span2 P Q (v - w) = 0 := by rw [map_sub, hvw, sub_self]
  have hz := h (v - w) h0
  exact sub_eq_zero.mp hz

end Probe10
