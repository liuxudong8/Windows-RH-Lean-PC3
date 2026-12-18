import BSD.MordellWeil
open BSD.MordellWeil
open scoped TensorProduct
noncomputable def MWRank : ℕ := (Module.rank ℚ (ℚ ⊗[ℤ] MW389)).toNat
#check @MWRank
example : Module ℤ MW389 := inferInstance
#check @Module.Finite
