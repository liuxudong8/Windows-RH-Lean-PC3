# -*- coding: utf-8 -*-
"""生成 74 号 docx：61a1 的复核，K 恒定的真正来源"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\74_61a1复核_K恒定是Waldspurger的内容.docx'

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
for attr in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, attr, Cm(2.5))


def set_run_font(run, cn='宋体', en='Times New Roman', size=12, bold=False):
    run.font.name = en
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), cn)
    rFonts.set(qn('w:ascii'), en)
    rFonts.set(qn('w:hAnsi'), en)


def para(text, cn='宋体', size=12, bold=False, align=None, indent=True,
         before=0, after=0, spacing=1.5):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = spacing
    pf.first_line_indent = Pt(24) if indent else Pt(0)
    if align is None:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        p.alignment = align
    r = p.add_run(text)
    set_run_font(r, cn=cn, size=size, bold=bold)
    return p


def heading(text, level=1):
    sizes = {1: 16, 2: 14, 3: 12}
    befores = {1: 14, 2: 11, 3: 9}
    afters = {1: 6, 2: 5, 3: 4}
    p = doc.add_paragraph(style='Heading %d' % level)
    pf = p.paragraph_format
    pf.space_before = Pt(befores[level])
    pf.space_after = Pt(afters[level])
    pf.line_spacing = 1.5
    pf.first_line_indent = Pt(0)
    pf.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=sizes[level], bold=True)
    return p


def formula(text, size=11.5):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=4, after=3, keep=True):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0
    pf.keep_with_next = keep
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=10.5)
    return p


def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def table(rows, widths=None, header=True, aligns=None, font=9.0):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows):
        tr = t.rows[i]
        trPr = tr._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if header and i == 0:
            trPr.append(OxmlElement('w:tblHeader'))
        for j, val in enumerate(row):
            cell = tr.cells[j]
            cell.vertical_alignment = 1
            if widths:
                cell.width = Cm(widths[j])
            p = cell.paragraphs[0]
            pf = p.paragraph_format
            pf.first_line_indent = Pt(0)
            pf.left_indent = Pt(0)
            pf.right_indent = Pt(0)
            pf.space_before = Pt(1)
            pf.space_after = Pt(1)
            pf.line_spacing = 1.0
            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif aligns:
                p.alignment = aligns[j]
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER
J = WD_ALIGN_PARAGRAPH.JUSTIFY

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('74 号　61a1 的复核：GZ 比例普适，K 恒定是 Waldspurger 的内容')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('正确方程、38 位吻合，以及恒定集恰好等于根数 +1 的集合')
set_run_font(r, cn='楷体', size=12)

para('一句话：61a1 的 GZ 比例与 43a1 一样精确，Ω·ĥ(P) 与 L′(1) 对到 10⁻³⁸；K 的恒定性也复现，但它的恒定集是 {−3, −4, −15, −19, −20}，不是 43a1 的 {−3, −7, −8, −20}——这五个恰好是 twist 根数为 +1 的判别式。所以恒定本身是 Waldspurger 恒等式的直接内容，不是需要解释的现象；真正有信息的是倍数 c_Δ²，而 c_Δ(−19) 在两条曲线上取值不同。')

heading('1　先修一个错：61a1 的方程', 1)

para('上一轮用 [1, 0, 0, −2, −1]，即 y² + xy = x³ − 2x − 1，PARI 给 N = 229、Ω = 2.0389879152862996、L′(1) = 1.0708644692496592——那是另一条曲线，不是 61a1。错误在一个符号：a₆ 取 −1 与 +1 之间跳了一条导子。')

para('枚举 a₁ ∈ {0,1}、a₂ ∈ {−1,0,1}、a₃ ∈ {0,1}、a₄ ∈ {−2,…,2}、a₆ ∈ {−1,0,1}，筛 ellglobalred 的导子 61，唯一命中')

formula('E: y² + xy = x³ − 2x + 1，  [a₁,a₂,a₃,a₄,a₆] = [1, 0, 0, −2, 1]，  Δ = −61。')

para('这个修正同时说明为什么之前的两个“61a1 数据”互相矛盾：N = 229 那组读数属于 229 上的曲线，而 60 号文档里的 L(−3) = 2.3029 是真的 61a1。两套数不能混用。')

heading('2　数据', 1)

caption('表 1　61a1 的 GZ 四要素')
table([
    ['量', '值'],
    ['方程', 'y² + xy = x³ − 2x + 1'],
    ['导子 N', '61'],
    ['判别式 Δ', '−61'],
    ['实周期 Ω', '6.1331931483945342109501160460435388216'],
    ['L′(1)', '0.48567365142658262511017135960073785231'],
    ['Heegner 点 P', '(1, 0)'],
    ['2P', '(0, 1)'],
    ['3P', '(−1, −1)'],
    ['ĥ(P)', '0.079187731362041943636554519799767450798'],
    ['挠群', '平凡（阶 1）'],
    ['根数', '−1'],
    ['61 处约化', 'I₁'],
    ['61 处 Tamagawa', '1'],
    ['ellrank', '[1, 1, 0, [[−1, 2]]]'],
], widths=[4.0, 12.0], aligns=[L, L], font=9.0)

para('P = (1, 0) 不是 2-torsion：代 y = 0 进方程给 (x − 1)(x² + x − 1) = 0，切线与曲线的第三交点不在 P，2P = (0, 1) ≠ O。ĥ(P) = 0.079187731362 与 60 号反解出的 P₋₃ = ±P 的预期一致。')

heading('3　GZ 核对', 1)

para('Gross–Zagier 对 rank 1 曲线给')

formula('L′(E, 1) = Ω · ĥ(P) · #Ш · ∏c_p / #E(Q)²_tors。')

para('代入 61a1 的读数：')

formula('6.1331931483945342… × 0.079187731362041944… = 0.48567365142658262511017135960073785230165。')

para('与 ellL1(E,1) 给 0.48567365142658262511017135960073785231 相比，差 −8.35×10⁻³⁹。这个差不是 GZ 的误差，是 ĥ 只取了 39 位有效数字：把 ĥ 的末位不确定度乘 Ω 正好是 10⁻³⁸ 量级。也就是说，两边在 38 位上一致，剩下的位数我们没有输入。')

caption('表 2　GZ 两边的数值')
table([
    ['量', '值'],
    ['Ω·ĥ(P)', '0.48567365142658262511017135960073785230165'],
    ['L′(1)', '0.48567365142658262511017135960073785231'],
    ['差', '−8.35×10⁻³⁹'],
    ['比值', '0.99999999999999999999999999999999999998'],
], widths=[5.0, 11.0], aligns=[L, L], font=9.0)

para('结论：GZ 比例不是 43a1 的偶然。两条曲线、两个不同的 Heegner 点、两套独立的 Ω 与 L′(1)，比例都精确闭合。')

heading('4　#Ш = 1', 1)

para('与 43a1 同一套三步，不依赖 BSD 猜想：')

para('一、ellrank 给 [1, 1, 0, [[−1, 2]]]：rank 1，2-Selmer 秩 1，Ш[2] 维数 0，所以 #Ш 是奇数。')

para('二、L′(1) = 0.4857… ≠ 0，由 Gross–Zagier 与 Kolyvagin，Ш 有限。')

para('三、61 是唯一坏素数，约化 I₁，local61 = [1, 5, [1,0,0,0], 1]，c = 1；挠群阶 1。')

para('奇数的平方、有限、局部因子全 1，只能 #Ш = 1。')

heading('5　K 的恒定性：恒定集等于根数 +1 的集合', 1)

para('用 60 号的 Mellin 公式重算 61a1 的 twisted L，公式是')

formula('L(E, Δ, 1) = 2 Σ χ_Δ(n) a_n n⁻¹ e^(−2πnc)，  c = 1/(|Δ|√N)，')

para('注意 c 的分母是 |Δ|√N 而不是 √(N|Δ|)：twist 的导子是 NΔ²，所以 c = 1/√(NΔ²)。这一步用错会给出一组看着合理、实际全错的数——上一轮就是这么错的。修正后 Δ = −3 给 L = 2.302947405530572，与 60 号的定值逐位相同；L(−3)/L(−4) = 1.15470053837925，与 2/√3 十六位相同。')

para('把 ten 个判别式排在一起，同时列出两条曲线的 twist 根数：')

caption('表 3　K = √|Δ|·L(E,χ_Δ,1) 与根数')
table([
    ['Δ', 'w₆₁', 'w₄₃', '√(|Δ|)·L（61a1）', '倍数'],
    ['−3', '+1', '+1', '3.988821913537878355632649', '1'],
    ['−4', '+1', '−1', '3.988821913537878355632649', '1'],
    ['−7', '−1', '+1', '0（L(1) = 0）', '—'],
    ['−8', '−1', '+1', '0（L(1) = 0）', '—'],
    ['−11', '−1', '−1', '0（L(1) = 0）', '—'],
    ['−15', '+1', '−1', '3.988821913537878355632649', '1'],
    ['−19', '+1', '+1', '3.988821913537878355632649', '1'],
    ['−20', '+1', '+1', '3.988821913537878355632649', '1'],
    ['−23', '−1', '−1', '0（L(1) = 0）', '—'],
    ['−24', '−1', '−1', '0（L(1) = 0）', '—'],
], widths=[1.8, 1.8, 1.8, 7.4, 2.0], aligns=[C, C, C, C, C], font=9.0)

para('读法很干净：w = +1 的五个判别式，K 全是 3.988821913537878355632649，逐位相同；w = −1 的五个，L(1) = 0，K = 0，不是“不恒定”，是函数方程逼出来的零。')

para('这不是发现，是 Waldspurger 恒等式的直接投影：')

formula('L(E, Δ, 1) = 3π (‖f‖²/‖g‖²) · c_Δ² / √|Δ|，  √|Δ|·L = 3π (‖f‖²/‖g‖²) · c_Δ²。')

para('右边与 Δ 无关，只乘一个整数平方 c_Δ²。所以只要 w_Δ = +1（L(1) 非零），√|Δ|·L 就自动是一个常数乘 c_Δ²。K 的“恒定性”不是现象，是这条恒等式的内容；真正需要计算的是 c_Δ，即 Heegner 点下降后在 E(Q) 里的指数。')

heading('6　−19 的 4 倍依赖曲线', 1)

para('表 3 的最后一列是倍数。61a1 上五个 w = +1 的判别式全是 1 倍，没有例外。43a1 上 −3、−7、−8、−20 是 1 倍，−19 是 4 倍。同一个 Δ = −19：')

formula('43a1：√19·L(E,χ₋₁₉,1) = 4K；  61a1：√19·L(E,χ₋₁₉,1) = K。')

para('所以 c₋₁₉ 不是 Δ 的函数，是 (E, Δ) 的函数：在 43a1 上等于 2，在 61a1 上等于 1。66 号把 −19 的 4 倍定成“唯一破例”，这个说法只对 43a1 成立，不是普适的破例——它记录的是 c₋₁₉(43a1) = 2，不是“−19 这个判别式特殊”。')

para('这也顺带解释了 65 号那句“K 的恒定性在 61a1 上也出现过，说明它是 split 判别式的普遍现象”：结论对，理由错了。恒定不是“split 判别式”的普遍现象，是 w = +1 的普遍现象；而 w 的符号由 ε_E 与 χ_Δ(−N) 决定，与判别式 split 与否没有直接关系。表 3 里 −4、−15 在 61a1 上是 w = +1 但在 43a1 上是 w = −1，就是反例。')

heading('7　结论', 1)

para('一、61a1 的正确方程是 [1, 0, 0, −2, 1]，N = 61，Ω = 6.1331931483945342，L′(1) = 0.4856736514265826。之前 N = 229 的读数作废。')

para('二、GZ 比例在 61a1 上精确成立，Ω·ĥ(P) 与 L′(1) 对到 10⁻³⁸，差距由 ĥ 的输入精度解释。GZ 不是 43a1 的偶然。')

para('三、#Ш = 1 有独立论证，rank 1、Ш[2] = 0、L′(1) ≠ 0、局部因子全 1。')

para('四、K = 3.988821913537878355632649 在 61a1 的 {−3, −4, −15, −19, −20} 上恒定，恰好是 w = +1 的集合。恒定是 Waldspurger 的内容，不是现象。')

para('五、c_Δ 依赖曲线：−19 在 43a1 上是 2（4K），在 61a1 上是 1（K）。66 号的“唯一破例”只对 43a1 成立。')

heading('8　下一步', 1)

para('现在靶子清楚了：c_Δ 是唯一有信息量的量，它是 Heegner 点下降的指数，等价于 Ш 的 p-部分是否非零。下一步不是再算曲线，是把 c₋₁₉(43a1) = 2 这条与 Ш 的 2-部分接通——如果 43a1 的 Ш 在 2 处非平凡，那 GZ 比例里的 #Ш 就不是 1，73 号的论证要重做；如果 Ш = 1 而 c = 2，那就是 Heegner 点不是生成元，需要解释它落在哪个更大的格子里。两条路都通向同一个问题：43a1 的 Ш[4] 与 2-Selmer 的差。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))