import Mathlib.NumberTheory.Height.MvPolynomial

namespace Height

variable {K : Type*} [Field K]

example (v : AbsoluteValue K ℝ) (x y : K) : v y = v ((x + y) - x) := by
  have e : y = (x + y) - x := by ring
  rw [e]

example (v : AbsoluteValue K ℝ) (x y : K) : v y = v ((x + y) - x) := by
  congr 1
  ring

end Height
