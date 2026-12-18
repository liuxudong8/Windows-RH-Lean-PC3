import BSD.HeightNorthcott

open BSD.HeightNorthcott

example (P : BSD.MW389) : P + P = P + P := rfl

example (P : BSD.MW389) : BSD.HeightNorthcott.hx BSD.E389 P = BSD.HeightNorthcott.hx BSD.E389 P := rfl

example (P : BSD.MW389) : BSD.HeightNorthcott.hx BSD.E389 (P + P) = BSD.HeightNorthcott.hx BSD.E389 (P + P) := rfl
