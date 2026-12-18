import BSD.MordellWeil
import Mathlib.LinearAlgebra.Dimension.Localization
namespace Probe4
open BSD.MordellWeil
#check @LinearMap.proj
#check @LinearMap.toSpanSingleton
variable {M : Type*} [AddCommGroup M] [Module ℤ M]
example (P Q : M) : True := by
  let f : (Fin 2 → ℤ) →ₗ[ℤ] M := (LinearMap.toSpanSingleton ℤ M P).comp (LinearMap.proj (R := ℤ) (φ := fun _ => ℤ) 0) + (LinearMap.toSpanSingleton ℤ M Q).comp (LinearMap.proj (R := ℤ) (φ := fun _ => ℤ) 1)
  have : f (fun _ => 1) = P + Q := by
    simp [f]
  trivial
end Probe4
