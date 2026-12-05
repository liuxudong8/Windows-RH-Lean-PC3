import shutil, os

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
BAK = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd.before.lean"
PATCHED = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DegreeSingleAdd9.lean"

if not os.path.exists(BAK):
    shutil.copy2(SRC, BAK)
    print("before-copy saved:", BAK)

shutil.copy2(PATCHED, SRC)
print("patched -> src, bytes", os.path.getsize(SRC))

# 校验：源里那 3 行原式已消失，新块已出现
t = open(SRC, encoding="utf-8").read()
assert "rho c δ ∘ₗ (LieAlgebra.ad R g (e i))) ∘ₗ strip" not in t, "旧式仍在"
assert "map_smul' r x := by" in t, "新块未到位"
print("verify OK")
