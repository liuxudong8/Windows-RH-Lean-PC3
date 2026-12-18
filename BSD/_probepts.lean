import BSD.MordellWeil
namespace Probe2
open BSD.MordellWeil

noncomputable def P : MW389 :=
  WeierstrassCurve.Affine.Point.some (-1) 1 (by
    rw [WeierstrassCurve.Affine.nonsingular_iff']
    refine ⟨?_, Or.inr ?_⟩
    · rw [WeierstrassCurve.Affine.equation_iff]; norm_num [E389]
    · norm_num [E389])

noncomputable def Q : MW389 :=
  WeierstrassCurve.Affine.Point.some 0 (-1) (by
    rw [WeierstrassCurve.Affine.nonsingular_iff']
    refine ⟨?_, Or.inr ?_⟩
    · rw [WeierstrassCurve.Affine.equation_iff]; norm_num [E389]
    · norm_num [E389])

#check @rank_fin_fun
#check @Module.rank_fin_fun
#check @Module.rank_pi_fintype
#check @Cardinal.toNat_mono
#check @Cardinal.toNat_lift
end Probe2
