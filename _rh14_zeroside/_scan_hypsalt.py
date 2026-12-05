# -*- coding: utf-8 -*-
"""扫 HypsAlt 字段：抽出字段名与类型文本，标注证据关键词。"""
import re

P = r"F:\F\BSD_GRH_RH\RH_14\lean\src\Development\AutomorphicArithmetic\ThetaCorrespondence\ThetaPairLifts\ThirdPlaceSeries\Hyps.lean"
lines = open(P, encoding="utf-8").read().split("\n")
body = lines[22:90]          # 第 23..90 行

fields, cur = [], None
for ln in body:
    m = re.match(r"^  (\S+)\s*:\s*(.*)$", ln)
    if m:
        if cur:
            fields.append(cur)
        cur = {"name": m.group(1), "type": m.group(2)}
    elif cur is not None and ln.strip():
        cur["type"] += " " + ln.strip()
if cur:
    fields.append(cur)

BIND = ["≃", "Equiv", "Surjective", "Bijective", "Injective", "⊤", "ncard",
        "Fintype.card", "Function.surj", "map "]
QUANT = ["≤", "∃ C", "BoundByConstant", "Decay", "∃ x0", "bound", "Size", "ε"]
ASYM = ["∧", "∀ hc"]

print("字段数 =", len(fields))
print()
for f in fields:
    t = f["type"]
    b = [k for k in BIND if k in t]
    q = [k for k in QUANT if k in t]
    print("%-8s | bind=%-28s | quant=%s" % (f["name"], ",".join(b) or "-", ",".join(q[:3]) or "-"))
    print("         type: %s" % t[:150])
