# -*- coding: utf-8 -*-
"""生成 40 号 docx：撤稿——a_t+b_t >= 2k-2"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\40_撤稿_a_t+b_t≥2k-2.docx'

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


def heading(text, level=1):
    sizes = {1: 15, 2: 13, 3: 12}
    befores = {1: 10, 2: 8, 3: 6}
    afters = {1: 4, 2: 3, 3: 2}
    p = doc.add_paragraph(style='Heading %d' % level)
    pf = p.paragraph_format
    pf.space_before = Pt(befores[level])
    pf.space_after = Pt(afters[level])
    pf.line_spacing = 1.35
    pf.first_line_indent = Pt(0)
    pf.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=sizes[level], bold=True)
    return p


def formula(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.35
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=12)
    return p


def caption(text, before=3, after=3):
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


def table(rows, widths=None, header=True):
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
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (i == 0 or j == 0) else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('40 号　撤稿：a_t + b_t ≥ 2k − 2（38 号第 5–6 节）')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('反例、恒等式、错在哪、连带作废')
set_run_font(r, cn='楷体', size=12)

para('一句话：38 号第 5–6 节的核心不等式 a_t + b_t ≥ 2k − 2 不成立。正确的关系是恒等式 a_t + b_t = Σ(g_i + h_i) − (k − 1) ≥ 0，且等号可达。错因是一处强弱偷换，反例就是 (III.66) 的两个移位函数本身。')

heading('1　撤什么')
para('撤 38 号第 5 节的不等式 a_t + b_t ≥ 2k − 2，以及第 6 节由它导出的强版本阈值 b ≥ 2x^{3.5}、表 2 第 2 列。撤的不是计算，是那条不等式本身。')

heading('2　反例')
para('取 k = 8、m = 4、t = 17、ord = 3（Ranks 十条全过）：')

caption('表 1　反例数据（_probe_M1_instance.py）')
table([
    ('项', '值'),
    ('u₁, …, u₈', '7/2, 5/2, 3/2, 1/2, −1/2, −3/2, −5/2, −7/2'),
    ('v₁, …, v₇', '3, 2, 1, 0, −1, −2, −3'),
    ('b', '8, 28, 48, 68'),
    ('e', '18, 38, 58, 78'),
    ('x_i、y_i', '全为 0'),
    ('a_t = x₁、b_t = −x_k', '0、0'),
    ('2k − 2', '14'),
], widths=[5.0, 10.5])

para('HCParam 九条与 (a)–(e) 全部通过：ν_i = W、R_i = W + δ 均为非负整数，W ≥ 0 取 w = ς。所以这不是越界参数，是合规解。')

heading('3　恒等式')
formula('x_i − y_i = g_i − 1/2，　y_i − x_{i+1} = h_i − 1/2，　g_i = u_i − v_i，h_i = v_i − u_{i+1}')
para('逐项相加，左侧望远镜求和得 x₁ − x_k：')
formula('a_t + b_t = x₁ − x_k = Σ_{i=1}^{k−1} (g_i + h_i) − (k − 1)')
para('u 半整数、v 整数，故 g_i、h_i ≥ 1/2，右端 ≥ 0；取等当且仅当全部间隙取最小 1/2——正是表 1 的情形。')

heading('4　错在哪')
para('源稿 3987–3988 行只给弱不等式 x_i ≥ y_i ≥ x_{i+1}，并明确说两条差是大于 −1/2 的整数。整数性只把 > −1/2 提升到 ≥ 0，38 号却把它读成 ≥ 1，于是 2k − 2 条链每条多算 1，凭空造出 2k − 2。这等价于额外假设全部间隙 ≥ 3/2，即把最小间隙翻倍。源稿没有这条。')
para('数值对照（k = 8）：间隙全 1/2 得 0；全 3/2 得 14 = 2k − 2；全 5/2 得 28。')

heading('5　连带作废')
para('38 号第 6 节的强弱阈值对照与表 2 第 2 列；“常数改 4 倍只挪两成”那句的比较对象消失。37 号把 a·rd_E ≥ k/2 标为“弱版本”这个叫法也取消——强版本不存在，没有强弱之分。')

heading('6　不受影响')
para('37 号的 a·rd_E ≥ k/2：路径为 a·rd_E ≥ w + a_t ≥ w ≥ ς ≥ k/2，只用 (a) 的 W ≥ 0、(d) 的 a_t ≥ 0 与 (e)，不经 (b)(c)。38 号把 (E1)(E2) 定位为 (d) 下游的结论。36 号的 j 依赖分离。39 号的平块塔与块高降 ≥ 2（只依赖 gap 约束，不碰端点）。')

heading('7　造数到了哪一层：像与原像')
para('账本映射')
formula('P：{格, 提升} ⟶ {(u,v,b,e,w)} ⟶ (ν_i, R_i) ⟶ 形状')
para('表 1 给出的是 P 的一次取值，落在像里。像非空只意味着 (a)–(e) 这套约束一致；(M) 要的是原像非空，即存在一个格，其度数就是这副账本。像非空是原像非空的必要条件，而且极弱——连最小解 u_i = (k+1−2i)/2、v_i = (k−2i)/2（x ≡ 0）都在像里。所以造数成功只排除一种反驳：账面自相矛盾。它不推进存在性一步。')
para('两个存在性必须分开写：')
para('账面存在性：存在 (u,v,b,e,w) 满足 Ranks 十条、HCParam 九条与 (a)–(e)。已判为真。', indent=True)
para('格层存在性：存在格与提升，其度数为该账本。未知；源稿只说“Nothing in this section proves that the lattices and maps of the construction exist”。', indent=True)
para('两者之间没有已建立的桥。这就是 (M) 的确切形状：是单点存在，不是全称；而且它要求的比“全体可行账本都可实现”弱得多——只要一个点。')
para('一条口径边界（承接第 6 节）。log‖z^a‖² = a! 不是待造的对象，是账本的函数，源稿把它当计算结果写在 §I.7（“After an exact cancellation of factorials, the total is M.”）。logΩ = γ + log(2π/√d) − L′/L(1, χ_d) 是 Kronecker 极限公式，等价于 Chowla–Selberg，对任何实二次域无条件成立，与构造无关。所以“造不出来”这个说法要撤：恒等式不是造的，是算的。')
para('本节判词一句：造数把账面存在性判真，把 (M) 的缺口从“数字”搬回了“对象”。')

heading('8　证据')
para('_probe_M1_instance.py、_probe_M1_instance.json；对照 _probe_M1_lift.py、_probe_M1_rows_extra.py。反例的可行性扫描：在扫过的参数范围内共 322 组满足 Ranks 全部十条。')

doc.save(OUT)
print('saved', OUT)