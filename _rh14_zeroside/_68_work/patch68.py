# -*- coding: utf-8 -*-
import copy, io, sys
from docx import Document
from docx.oxml.ns import qn

SRC = r"C:\proj2\_rh14_zeroside\68_周期作为单位_L比Omega与SHA的定位.docx"
doc = Document(SRC)

log = []

def rewrite_para(p, text):
    rpr = None
    if p.runs:
        rpr_el = p.runs[0]._element.find(qn('w:rPr'))
        if rpr_el is not None:
            rpr = copy.deepcopy(rpr_el)
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    run = p.add_run(text)
    if rpr is not None:
        run._element.insert(0, rpr)

def patch(contains, new, label):
    hit = None
    for p in doc.paragraphs:
        if contains in p.text:
            hit = p
            break
    if hit is None:
        log.append("MISS " + label)
        return
    rewrite_para(hit, new)
    log.append("OK   " + label)

def set_cell(cell, text):
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for r in list(p.runs[1:]):
            r._element.getparent().remove(r._element)
    else:
        p.add_run(text)

# ---------- 1. 标题 ----------
patch("68 号　周期作为单位",
      "68 号　周期作为单位：L/Ω = ∏c_p·m² 与 SHA = 4 的定位",
      "title")

# ---------- 2. 一句话 ----------
patch("结果是一个干净的等式",
      "一句话：67 号留下的“把整除性增益与 Chowla–Selberg 常数对齐”这条路，本轮判定做不到，原因有两层——增益公式里的列数拿不到，三条曲线也都不是 CM 曲线。但另有一条可执行的路走通了：穷举 43a1 上各判别式的 twisted L 值与 twist 曲线的实周期之比。结果是一个干净的等式 L/Ω = ∏c_p·m²，其中 m 是 Heegner 点 P_Δ 在 Mordell–Weil 群里的倍数，∏c_p 是 twist 的 Tamagawa 积。五个分裂判别式里有四个的 ∏c_p = 2，只有 D = −8 是 1。66 号那个来路不明的“4”，来源是 SHA = 4。",
      "one-line")

# ---------- 3. 五个分裂判别式 ----------
patch("五个分裂判别式，四个给 2",
      "五个分裂判别式，四个给 2，一个给 8；但其中 D = −8 的 2 是上一版取错模型时的读数，按最小模型重算是 1。五个惰性判别式全部给 0，与 sign 为 −1 的预期一致。这里最该盯住的是那个 8：它出现在 D = −19，而 −19 正是 66 号里 P_Δ = 2P 的那一个。",
      "five-split")

# ---------- 4. Tamagawa 段 ----------
patch("结果是：−3 的 Tamagawa 积为 2",
      "结果是：−3 的 Tamagawa 积为 2，−7 为 2，−8 为 1，−19 为 2，−20 为 2；五点 torsion 全为 1。注意 −8 的取值：用 elltamagawa 直接取最小模型，积为 1，不是上一版写的 2。把这些数代入公式反解 #SHA。",
      "tamagawa")

# ---------- 5. -8 整段 ----------
patch("−8 是一个必须记下的例外",
      "−8 是本版对初稿的第二处订正，而且订正的方向与上一版相反。它的 L/Ω 精确等于 1，torsion 为 1，Tamagawa 积实测为 1，故公式给 #SHA = 1。这与 Cassels 平方性相容，也与 2-Selmer 的计算一致：#SHA[2] = 1，沙群的 2-部分平凡，故 #SHA 为奇数，只能是 1。\n" \
      "两版订正的过程值得记下。初稿记 c₂ = 1、反解 #SHA = 2，与平方性冲突；上一版把 c₂ 改成 2，方向对了，数值仍然错——那个 2 来自非最小模型的周期。twist 曲线 E^{−8} 的最小模型是 y² + y = x³ + x² − x − 3，在 2 处为 additive reduction，Tate 给出的 c₂ 是 1，不是 2。上一版取到的 0.963915531883 是 ellglobalred 变换（u = 2）之前的非最小模型周期，最小模型的实周期是 1.927831063765，两者正好差一个 u。\n" \
      "同时还查出两条方程抄错了。E^{−8} 不是 y² + y = x³ − 8x² − 8x，后者导子 111077；E^{−19} 也不是 y² + y = x³ − 19x² − 19x，后者导子 2659821。E^{−19} 的最小模型是 y² + y = x³ − x² − 120x − 2183。数值结论未受影响，因为 L 值与周期一律由 elltwist 与 lfun 算出，受影响的只是文档里抄录的方程。",
      "minus-8-para")

# ---------- 6. §5 标题 ----------
patch("5　那个等式",
      "5　那个等式：L/Ω = ∏c_p·m²",
      "sec5-title")

# ---------- 7. §5 首段 ----------
patch("把表 3 的最后两列并起来看",
      "把表 3 的 L/Ω 与 ∏c_p 两列并起来看：五点的 m² 分别是 1、1、1、4、1，L/Ω 分别是 2、2、1、2、8，∏c_p 分别是 2、2、1、2、2。L/Ω 除以 ∏c_p，五点全部落回 m²：",
      "sec5-lead")

# ---------- 8. 公式段 ----------
patch("L(E, χ_D, 1) / Ω_D = 2 m²",
      "L(E, χ_D, 1) / Ω_D = ∏c_p · m²　（PARI 的 ∫dx/y 约定）",
      "formula-1")

# ---------- 9. 十四个点 ----------
patch("十四个点，十三个 m = 1",
      "十四个点，十三个 m = 1，一个 m = 2。等式 L/Ω = ∏c_p·m² 全部成立；其中 ∏c_p = 1 的只有 43a1 的 −8 一处，所以它看起来不像 2m²。",
      "fourteen")

# ---------- 10. 两层 2 ----------
patch("这里必须更正一句：那个常数 2 不是经验值",
      "这里必须更正一句，而且这次是推翻上一版自己的说法。上一版把那个 2 解释成 PARI 的 ∫dx/y 与文献 2∫dx/y 的约定差。这个解释只在 −3、−7、−20、−19 四个点上碰巧成立，因为它们的 ∏c_p 恰好等于 2。−8 的 ∏c_p = 1，L/Ω = 1，写不成 2m²；上一版为了让表格整齐，把它的 Ω 换成了非最小模型的值，分母缩小一半，比值就变成了 2。\n" \
      "正确的分解有两个 2，不能混为一谈。其一，周期约定：PARI 的 E.omega[1] 取 ∫dx/y，文献 BSD 多取 2∫dx/y，Ω 差一个因子 2，这是记账方式，与算术无关。其二，Tamagawa 积：在 PARI 约定下 L/Ω = ∏c_p·#SHA/#tors²，而 #SHA = m²（Cassels 平方性），所以 L/Ω = ∏c_p·m²。−3、−7、−20、−19 的 ∏c_p = 2，−8 的 ∏c_p = 1。\n" \
      "上一版把其二误认成其一。这不改变任何数值结论，但改变了这个等式的地位：L/Ω = ∏c_p·m² 就是 BSD 的 rank 0 精确公式，配上 #SHA = m² 这一条经验观察，没有多余常数。",
      "two-twos")

# ---------- 11. 2∫ 公式段 ----------
patch("L(E, χ_D, 1) = Ω_D · m²　（2∫ 约定）",
      "L(E, χ_D, 1) = Ω_D · m²　（仅当 ∏c_p = 2；2∫ 约定）",
      "formula-2")

# ---------- 12. 61a1 验算 ----------
patch("用 61a1 的 D = −3 验一下",
      "用 61a1 的 D = −3 验一下。它的 ∏c_p 也是 2（3 处分裂，c₃ = 2），所以在 2∫ 约定下 Ω₋₃ = 2.3029474055305722，L(E, χ₋₃, 1) = 2.3029474055305722，比值正好是 1 = m²。43a1 的 D = −3 同理，L 与 2∫ 周期的值都是 3.1481349443。那个整齐的 m² 是 ∏c_p = 2 的结果；−8 的 ∏c_p = 1，换到 2∫ 约定反而落到 1/2，不是整数。真正的等式始终是 L/Ω = ∏c_p·m²。",
      "calib-61a1")

# ---------- 13. §6 插入 Selmer 段 ----------
anchor = None
for p in doc.paragraphs:
    if "沿着链条走一遍" in p.text:
        anchor = p
        break
if anchor is None:
    log.append("MISS selmer-anchor")
else:
    newp = anchor.insert_paragraph_before("")
    newp.style = anchor.style
    if anchor.runs:
        rpr_el = anchor.runs[0]._element.find(qn('w:rPr'))
        if rpr_el is not None:
            newp.add_run("")._element.insert(0, copy.deepcopy(rpr_el))
    pPr = anchor._p.find(qn('w:pPr'))
    if pPr is not None:
        newp._p.insert(0, copy.deepcopy(pPr))
    txt = ("这条链现在有四条独立证据。解析侧：L/Ω = 8，配 ∏c_p = 2 得 #SHA = 4。算术侧：2-Selmer 给出 #SHA[2] 的维数为 2，即 4 | #SHA（PARI 2.17 的 ellrank 返回四元组 [r₁, r₂, s, L]，第三位 s 即源码 ellrank.c 中的 sha2 = dim − dim(selker)，实测 s = 2；同一算法对 43a1 给 s = 0，与其 #SHA = 1 一致）。平方性：Cassels 把 #SHA 压到 {4, 16, 36, …}。上界：Kolyvagin 的 index 公式，P_Δ = 2P 而 E(K) 秩为 1，index 为 2，故 #SHA(E/K) 整除 4，又 #SHA(E/K) = #SHA(43a1)·#SHA(E^{−19}) = 1·#SHA(E^{−19})，于是 #SHA(E^{−19}) = 4。四条合起来，那个 4 不再依赖 BSD 的精确公式。")
    for r in list(newp.runs):
        r._element.getparent().remove(r._element)
    newp.add_run(txt)
    log.append("OK   selmer-para")

# ---------- 14. 结论二 ----------
patch("二、43a1 上五个分裂判别式的 L/Ω 全部是整数",
      "二、43a1 上五个分裂判别式的 L/Ω 全是整数：−3、−7、−20 为 2，−8 为 1，−19 为 8；五个惰性判别式全为 0。",
      "concl-2")

# ---------- 15. 结论四 ----------
patch("四、反解出 #SHA(E^{−19}) = 4",
      "四、反解出 #SHA(E^{−19}) = 4；其余四个分裂判别式的沙群均为 1。−8 的订正一共两版：初稿记 ∏c_p = 1、反解 #SHA = 2，违反平方性；第二版改成 ∏c_p = 2、#SHA = 1，方向对、数值错；本版确认 ∏c_p = 1、L/Ω = 1、#SHA = 1，并由 2-Selmer（#SHA[2] = 1）独立验证。66 号的“4”由此获得算术身份。",
      "concl-4")

# ---------- 16. 结论五 ----------
patch("五、三条曲线十四个 twist 满足 L/Ω = 2m²",
      "五、三条曲线十四个 twist 满足 L/Ω = ∏c_p·m²；∏c_p = 2 的十三个点看起来是 2m²，唯一的例外是 43a1 的 −8（∏c_p = 1，L/Ω = 1）。这个等式就是 BSD 的 rank 0 精确公式，配上 #SHA = m² 这一条经验观察，没有多余常数。61a1 与 37a1 的周期同样取自 elltwist 后的曲线，是否全部落在最小模型上尚未逐条复核。",
      "concl-5")

# ---------- 17. 表 1 的 -8 行 ----------
t1 = doc.tables[0]
r8 = None
for row in t1.rows:
    if row.cells[0].text.strip() == "−8":
        r8 = row
        break
if r8 is None:
    log.append("MISS table1-minus8")
else:
    set_cell(r8.cells[3], "1.927831063765")
    set_cell(r8.cells[4], "1.000000000000")
    log.append("OK   table1-minus8")

# ---------- 18. 表 3 的 -8 行 ----------
t3 = doc.tables[2]
r8 = None
for row in t3.rows:
    if row.cells[0].text.strip() == "−8":
        r8 = row
        break
if r8 is None:
    log.append("MISS table3-minus8")
else:
    set_cell(r8.cells[1], "1")
    set_cell(r8.cells[2], "1")
    log.append("OK   table3-minus8")

# ---------- 19. 表 4 拆行 ----------
t4 = doc.tables[3]
target = None
for row in t4.rows:
    if row.cells[0].text.strip() == "43a1" and "−8" in row.cells[1].text:
        target = row
        break
if target is None:
    log.append("MISS table4-split")
else:
    target.cells[1].text = target.cells[1].text  # noop
    set_cell(target.cells[1], "−3, −7, −20")
    new_tr = copy.deepcopy(target._tr)
    target._tr.addnext(new_tr)
    log.append("OK   table4-split")

t4 = doc.tables[3]
rows = t4.rows
for i, row in enumerate(rows):
    if row.cells[0].text.strip() == "43a1" and row.cells[1].text.strip() == "−3, −7, −20":
        if i + 1 < len(rows):
            nr = rows[i + 1]
            set_cell(nr.cells[1], "−8")
            set_cell(nr.cells[2], "1")
            set_cell(nr.cells[3], "1")
            set_cell(nr.cells[4], "1")
            log.append("OK   table4-newrow")
        break

doc.save(SRC)
print("\n".join(log))