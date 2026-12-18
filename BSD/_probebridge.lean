import BSD.TwoTorsionQuotient
import BSD.MordellWeil
import Mathlib.LinearAlgebra.Dimension.Torsion.Basic
import Mathlib.LinearAlgebra.Dimension.Localization
import Mathlib.RingTheory.Localization.BaseChange

namespace Probe
open Submodule
open scoped TensorProduct nonZeroDivisors
open BSD.TwoTorsionQuotient BSD.MordellWeil

variable {M : Type*} [AddCommGroup M] [Module ℤ M]

section
attribute [-instance] AddCommGroup.toIntModule

theorem bridge : torsionFreeRank M = (Module.rank ℚ (ℚ ⊗[ℤ] M)).toNat := by
  rw [torsionFreeRank]
  have : IsLocalizedModule (ℤ⁰ : Submonoid ℤ) (TensorProduct.mk ℤ ℚ M 1) :=
    IsLocalization.tensorProduct_isLocalizedModule (S := ℤ⁰) (R := ℤ) (A := ℚ) (M := M)
  have h1 : Module.finrank ℤ (M ⧸ Submodule.torsion ℤ M) = Module.finrank ℤ M :=
    finrank_quotient_eq_of_le_torsion (M' := Submodule.torsion ℤ M) le_rfl
  have h2 : Module.finrank ℤ M = Module.finrank ℤ (ℚ ⊗[ℤ] M) :=
    (IsLocalizedModule.finrank_eq (p := ℤ⁰) (f := TensorProduct.mk ℤ ℚ M 1) le_rfl).symm
  have h3 : Module.finrank ℤ (ℚ ⊗[ℤ] M) = Module.finrank ℚ (ℚ ⊗[ℤ] M) :=
    (IsFractionRing.finrank_right_eq ℤ ℚ (ℚ ⊗[ℤ] M)).symm
  rw [h1, h2, h3]
  exact rfl

end

theorem bridgeMW : torsionFreeRank MW389 = MWRank := bridge (M := MW389)

end Probe
