import BSD.ParaProof
import Mathlib.NumberTheory.Height.MvPolynomial

open MvPolynomial

example : (C (4:ℚ) * X (0:Fin 2) ^ 2 * X (1:Fin 2) ^ 2 : MvPolynomial (Fin 2) ℚ).IsHomogeneous 4 := by
  have h : ((X (0:Fin 2) ^ 2 * X (1:Fin 2) ^ 2) : MvPolynomial (Fin 2) ℚ).IsHomogeneous 4 :=
    (isHomogeneous_X_pow (0:Fin 2) 2).mul (isHomogeneous_X_pow (1:Fin 2) 2)
  have h2 := IsHomogeneous.C_mul (R := ℚ) h (4:ℚ)
  simpa [mul_assoc] using h2

example : (C (2:ℚ) * X (0:Fin 2) * X (1:Fin 2) ^ 3 : MvPolynomial (Fin 2) ℚ).IsHomogeneous 4 := by
  have h : ((X (0:Fin 2) * X (1:Fin 2) ^ 3) : MvPolynomial (Fin 2) ℚ).IsHomogeneous 4 :=
    (isHomogeneous_X (σ := Fin 2) (R := ℚ) 0).mul (isHomogeneous_X_pow (1:Fin 2) 3)
  have h2 := IsHomogeneous.C_mul (R := ℚ) h (2:ℚ)
  simpa [mul_assoc] using h2

example : (C (3:ℚ) * X (1:Fin 2) ^ 4 : MvPolynomial (Fin 2) ℚ).IsHomogeneous 4 := by
  have h : ((X (1:Fin 2) ^ 4) : MvPolynomial (Fin 2) ℚ).IsHomogeneous 4 :=
    isHomogeneous_X_pow (1:Fin 2) 4
  have h2 := IsHomogeneous.C_mul (R := ℚ) h (3:ℚ)
  simpa using h2
