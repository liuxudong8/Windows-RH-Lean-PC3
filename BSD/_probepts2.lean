import BSD.MordellWeil
import BSD.TwoTorsionQuotient
open scoped TensorProduct nonZeroDivisors
namespace Probe3
open BSD.MordellWeil
open Module

#check @rank_lt_aleph0
#check @IsLocalizedModule.lift_rank_eq
#check @IsFractionRing.rank_right_eq
#check @Cardinal.lift_le_lift
#check @Module.Finite.baseChange

end Probe3
