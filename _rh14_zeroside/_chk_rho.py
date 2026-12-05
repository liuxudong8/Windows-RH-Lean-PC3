import json, os
B = r"C:\proj2\_rh14_zeroside"
J = json.load(open(os.path.join(B, "_rowsrc_frontier.json"), encoding="utf-8"))
closure = set(J["closure"]); built = dict(J["built"])
sch = os.path.join("Formalism", "SharpRestriction", "Divisibility", "SchurIrreducible.lean")
rho = os.path.join("Formalism", "LocalRingCardinality", "RhoDetPrimeEqMuTildeMulChiPow.lean")
print("sch in closure:", sch in closure)
print("rho in closure:", rho in closure)
print("rho in built map:", rho in built, built.get(rho))
deps = [m.replace(".", os.sep) + ".lean" for m in J["imports"][sch]]
print("sch deps:", deps)
print("rho is sch dep:", rho in deps)
print("rho olean:", os.path.exists(os.path.join(r"F:\F\BSD_GRH_RH\RH_14\lean\.lake\build\lib\lean", rho[:-5] + ".olean")))
