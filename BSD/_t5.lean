import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic
import Mathlib.Tactic
open Polynomial
variable (W : WeierstrassCurve ℚ) (x : ℚ)
noncomputable def quadPoly : ℚ[X] :=
  X ^ 2 + C (W.a₁ * x + W.a₃) * X - C (x ^ 3 + W.a₂ * x ^ 2 + W.a₄ * x + W.a₆)
example : (quadPoly W x).coeff 2 = 1 := by
  simp only [quadPoly, Polynomial.coeff_add, Polynomial.coeff_sub, Polynomial.coeff_X_pow,
    Polynomial.coeff_C_mul_X, Polynomial.coeff_C, Polynomial.C_pow]
  norm_num
example : quadPoly W x ≠ 0 := by
  intro h
  have h2 : (quadPoly W x).coeff 2 = 1 := by
    simp only [quadPoly, Polynomial.coeff_add, Polynomial.coeff_sub, Polynomial.coeff_X_pow,
      Polynomial.coeff_C_mul_X, Polynomial.coeff_C, Polynomial.C_pow]
    norm_num
  rw [h] at h2
  simp at h2
