import Mathlib.NumberTheory.Height.NumberField
import Mathlib.NumberTheory.Height.Northcott

open Height
example : Northcott (logHeight₁ (K := ℚ)) := inferInstance
#check @Polynomial.finite_setOfPred_isRoot
#check @WeierstrassCurve.Affine.nonsingularPointEquiv
#check @WeierstrassCurve.Affine.equation_iff
