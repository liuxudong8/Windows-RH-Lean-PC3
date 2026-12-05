# -*- coding: utf-8 -*-
"""生成 42 号 docx：(II.44) 的间隙与 (M) 的松量"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\42_(II.44)的间隙与(M)的松量.docx'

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
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    set_run_font(r, cn=cn, size=size, bold=bold)
    return p


def heading(text, level=2):
    sizes = {1: 15, 2: 13, 3: 12}
    befores = {1: 10, 2: 8, 3: 6}
    afters = {1: 4, 2: 3, 3: 2}
    p = doc.add_paragraph(style='Heading %d' % level)
    pf = p.paragraph_format
    pf.space_before = Pt(befores[level])
    pf.space_after = Pt(afters[level])
    pf.line_spacing = 1.3
    pf.first_line_indent = Pt(0)
    pf.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=sizes[level], bold=True)
    return p


def formula(text, size=12):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=4, after=3):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0
    pf.keep_with_next = True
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


def table(rows, widths=None, header=True, aligns=None):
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
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER
R = WD_ALIGN_PARAGRAPH.RIGHT

# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('42 号　(II.44) 的间隙与 (M) 的松量')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('一条工具不等式的适用范围；撤回“全部内容”的说法')
set_run_font(r, cn='楷体', size=12)

para('一句话：(II.44) 的间隙等于最大斜率减平均斜率，取等当且仅当半稳定。但它只是 (M) 这条链上四处松量之一。最小点处实测为 0、75.678、208 + w，斜率间隙归零并不意味着 (M) 退化成恒等式。')

heading('1　命题与工具')
para('(M) 的命题层在 (I.25)(I.26)：')
formula('P = Σ_{p≠2,q} Σ_{h≥1} (a/p^h − w_cell(p^h))_+ (1 − χ_d(p^h)) log p', size=11)
formula('M = a (log a − 1 − γ + L′/L(1, χ_d) − ⟨log w⟩)', size=11)
para('(M) 说的是 |Σ_{u,t,j} (P_{u,t,j} − M_{u,t,j})| ≤ E：每个格子上的素数计数与期望之差，可求和到 E。这是关于素数在 2n 个格子里分布不规则性的命题，不是关于斜率的命题。')
para('工具在 §6.8：')
formula('μ(L) + (1/r) log[M : T(L)] ≤ μ(M) + log‖T‖', size=11)
para('整除在左，大小在右。它的作用是把 P 的整除信息折成斜率语言；折的时候丢掉的量，就是间隙。')

heading('2　归一化之后是 AM–GM')
para('取 L = M = Z^r，则 μ = 0、[M : T(L)] = |det T|、‖T‖ = σ_max，上式成为')
formula('(1/r) Σ_i log σ_i ≤ log σ_max')
para('即几何平均不超过最大奇异值。间隙因此有闭式：')
formula('gap = log σ_max − (1/r) Σ_i log σ_i = 最大斜率 − 平均斜率')
para('右端恒非负，取等当且仅当全部奇异值相等。')

heading('3　取等的四种说法')
para('σ_i 全等 ⟺ T*T = λI ⟺ 斜率全等 ⟺ x ≡ 0。第一条是 (E2)，最后一条是最小解。四者是同一条件，所以 (E2) 不是额外假设，它是“斜率全等”的矩阵形式。')
para('核验：4000 个随机整数方阵，违反 gap ≥ 0 的 0 例；gap = 0 的 3 例经断言全部奇异值相等。源稿自举的例子 T = diag(6, 10) 给 2.047172 ≤ 2.302585，gap = 0.255413。最小点 T = W·I（W = 10、51、87）的 gap 均在 1e−15 以内。')

heading('4　散布与间隙')
caption('表 1　散布 x₁ − x_k 与间隙（k = 8）')
table([
    ('构型', '散布', '间隙', '间隙/散布'),
    ('最小解 x ≡ 0', '0', '0.0000', '—'),
    ('散布 1，集中首步 x = (1, 0, …, 0)', '1', '0.8750', '0.875'),
    ('散布 1，集中末步 x = (1, …, 1, 0)', '1', '0.1250', '0.125'),
    ('均匀步长 1', '7', '3.5000', '0.500'),
    ('40 号式 (14, 12, …, 0)', '14', '7.0000', '0.500'),
], widths=[7.0, 3.0, 3.0, 3.0], aligns=[L, C, C, C])
para('间隙 = x₁ − (1/k)Σx_i = (1/k)Σ_i (x₁ − x_i)，故恒有 0 ≤ 间隙 ≤ 散布。散布两端都可达：下端 0 是最小解，上端由 (d) 的 x₁ = a_t ≤ W 与 0 ≤ b_t ≤ W 给出 2W。38 号撤掉的 2k − 2 落在区间内部（W ≥ k − 1 时），这是它当初看着合理的原因。')
para('订正（见 43 号 §7）：散布为 1 时两端分别由 x = (1, 0, …, 0) 与 x = (1, …, 1, 0) 取到，间隙 0.875 与 1/k；本表上一版第二行把上端 0.875 误记为“最小非零”，最小正间隙实为 1/k = 0.125。')

heading('5　松量不止一处')
caption('表 2　最小点（j = 1，W = 10，k = 8）各环节的余量')
table([
    ('环节', '最小点余量'),
    ('(II.44) 斜率间隙', '0'),
    ('(III.69) Σh(ν_i) − log H 对 h(ν₁) + B·L_a', '75.678（左端 −62.652，界 13.026）'),
    ('(III.70) Σν_i − kw − a* 对 k(ς + Δ) + w + B', '2kς + kΔ + w + B ≈ 208 + w'),
    ('(III.64) log λ ≥ Σ log H(A⁺_ρ) − 8fϱ²L', '未核'),
], widths=[9.0, 6.5], aligns=[L, C])
para('斜率间隙为零的那一刻，(III.69) 余七十六，(III.70) 余两百多，两者都与斜率散布无关：一个是阶乘对 Stirling 的余量，一个是盒数的余量。所以间隙不是唯一松量。')

heading('6　判词')
para('间隙为零，废掉的是 (II.44) 这一步，不是 (M)。(M) 在最小点仍是非平凡的算术命题：P − M 不为零，素数照样不规则，E 那一侧照旧要估。最小点真正的性质是——它让链路中唯一一条与斜率散布有关的环节失效，其余环节照旧运转。')
para('这也解释了“造得出却没信息”的机制：不是 (M) 成了恒等式，是那一步不再提供约束。')

heading('7　订正')
para('撤回上一轮的表述“(M) 的全部内容是平均斜率 ≤ 最大斜率 + 修正”。三处错：一，把工具当命题——(M) 的内容是素数偏差可求和，间隙是折算时丢的量；二，“唯一”为假，见表 2；三，退化的对象错了——退化的是那一步。')
para('这是同一类错的第三次。第一次，把“大小侧独立可计算性”当缺口（源稿 §I.7 已把 a! 算完）；第二次，把“账本一致”当存在性（40 号第 7 节）；第三次，把“工具间隙”当命题内容。三次都是把方法、口径或工具的一个量，升格为命题本身。')

heading('8　证据')
para('_probe_M1_gap.py（gap ≥ 0、取等判据、散布对照）；_probe_M1_slack.py 与 41 号第 7 节（(III.69) 精确余量）。')

doc.save(OUT)
print('saved', OUT)