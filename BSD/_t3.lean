import Mathlib
example (a b : ℕ) (h : 0 < b) : b * a / b = a := by exact Nat.mul_div_cancel_left a h
example (a b : ℕ) (h : 0 < b) : a * b / b = a := by exact Nat.mul_div_cancel a h
