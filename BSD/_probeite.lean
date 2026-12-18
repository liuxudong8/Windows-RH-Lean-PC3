import BSD.EulerSystem
namespace T
open BSD.EulerSystem
example : Rank Curve389a1 Rat = BSD.MordellWeil.MWRank := by
  unfold Rank
  simp
example {E K : Type} (h : ¬(E = Curve389a1 ∧ K = Rat)) : Rank E K = legacyRank E K := by
  unfold Rank
  simp [h]
end T
