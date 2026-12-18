import Mathlib.Tactic
example (a b c : ℝ) (h : -c ≤ a - b - c) : b ≤ a + c := by linarith
example (a b c : ℝ) (h : -c ≤ a - b - c) : b ≤ a + c := by linarith [h]
