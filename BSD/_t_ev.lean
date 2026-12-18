import BSD.ParaAlg
import Mathlib.NumberTheory.Height.EllipticCurve

example (a b D : ℚ) : (D • ![a, b, (1 : ℚ)]) (1 : Fin 3) = D * b := by simp

example (a b D : ℚ) : (D • ![a, b, (1 : ℚ)]) (2 : Fin 3) = D := by simp

example (a b D : ℚ) : ![a, b, (1 : ℚ)] (2 : Fin 3) = 1 := by simp

example (a b D : ℚ) : ![a, b, (1 : ℚ)] (1 : Fin 3) = b := by
  decide
