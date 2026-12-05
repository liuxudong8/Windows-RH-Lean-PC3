import shutil, os

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src\Formalism\LocalRingCardinality\DataLevel.lean"
BAK = r"F:\F\BSD_GRH_RH\RH_14\lean\_scratch\DataLevel.before.lean"
OPT = "set_option synthInstance.maxHeartbeats 100000\n"

if not os.path.exists(BAK):
    shutil.copy2(SRC, BAK)
    print("before-copy saved:", BAK, os.path.getsize(BAK))

t = open(SRC, encoding="utf-8").read()
if "synthInstance.maxHeartbeats" in t:
    print("already patched, skip")
else:
    anchor = "import Formalism.SatakeDualWeyl.StatementC\n"
    assert anchor in t
    t = t.replace(anchor, anchor + "\n" + OPT, 1)
    open(SRC, "w", encoding="utf-8").write(t)
    print("inserted option; bytes", os.path.getsize(SRC))

# 校验
t2 = open(SRC, encoding="utf-8").read()
assert "set_option synthInstance.maxHeartbeats 100000" in t2
i = t2.find("set_option synthInstance.maxHeartbeats")
print("context:", t2[max(0, i-40):i+60].replace("\n", " | "))
