import BSD.ParaFull

open BSD.MordellWeil BSD.HeightNorthcott
open WeierstrassCurve Height

namespace BSD.ParaFull

example (P : MW389) : hx E389 (-P) = hx E389 P := by
  rw [WeierstrassCurve.Affine.Point.neg_def]
  rcases P with (_ | ⟨x, y, h⟩) <;> simp [hx, xOf, WeierstrassCurve.Affine.Point.neg]

end BSD.ParaFull
