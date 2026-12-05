# -*- coding: utf-8 -*-
"""生成 37 号 docx：(d) 的组合自检与隐藏尺度条件"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\37_(d)的组合自检与隐藏尺度条件.docx'
PNG = r'C:\proj2\_rh14_zeroside\_probe_M1_dgeo.png'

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


def formula(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.5
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=12)
    return p


def caption(text, before=4, after=4, keep=True):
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


def tablenote(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(2)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.0
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=9)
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
            pf.space_before = Pt(2)
            pf.space_after = Pt(2)
            pf.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (i == 0 or j == 0) else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('37 号　(d) 的组合自检：一条被隐藏的尺度条件')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('a·rd_E ≳ k/2，以及 ε 小时的 x₀(ε)')
set_run_font(r, cn='楷体', size=12)

para('一句话：把 (a) 与 (d) 放在一起，(d) 的全部效力收缩成一个标量条件 a·rd_E ≳ k/2；而 36 号用来演示的那组参数（k=20、a_t=800）自己在 j≤83 处违反 (III.70)，所以它不是可行参数点，那张表的绝对值只能当斜率响应的演示。')
para('本文同时订正 36 号两处：表 3 的适用性，以及第 5 节的窗口 m≤298。')
para('注意口径：本文的 a·rd_E ≳ k/2 只是弱版本（只用了 (a) 与 (d)）。38 号用 (b)(c)(d) 把它加强为无需 (a) 的 a·rd_E ≥ 2k−2，常数大 4 倍，本文保留弱版本仅作对照。')

heading('1　这一轮自检要回答什么')
para('36 号把 “Row by row” 的四条输入写成 (a) W≥0、(b) 度数非负、(c) 端点单调、(d) 端点界 w+a_t≤a·rd_E，并断言这些输入“数值极松”。这个断言只对了一半。')
para('组合自检要回答的是：这四条输入在算术上是否互相相容，若不，哪一条先破。它不回答“几何从哪里来”——那是 (E1)(E2) 具体化的事，见第 6 节。')

heading('2　盒数界不是装饰，它等价于 k ≳ a_t')
para('逐行比较除了 (a)(d)，还隐式用到盒数界 (III.70)：')
formula('Σ_{i=1}^{k} |x_i| ≤ 2kς(m) + kΔ + w + B')
para('按最坏情形 Σx_i = k·a_t 代入（首行取到上端 x₁=a_t、其余行不下落），余量为')
formula('B_j = 2kς(j) + kΔ + w + B + a_t − k·a_t')
para('取 36 号那组参数 k=20、t=3、w=1000、a_t=800、Δ=20、B=150，实测：')

caption('表 1　盒数余量 B_j（_probe_M1_dgeo.py）')
table([
    ('j', 'ς(j)', 'B_j', '判定'),
    ('1', '12', '−13 170', '违反'),
    ('50', '208', '−5 330', '违反'),
    ('100', '408', '+2 670', '满足'),
    ('200', '808', '+18 670', '满足'),
], widths=[3.5, 3.5, 4.5, 4.0])

para('每个 j 增 2k(t+1)=160，与公式逐格吻合。临界值')
formula('ς* = a_t/2 − (kΔ + w + B + a_t)/(2k) = 341.25　⇒　j ≥ 84')
para('所以 36 号表 3 那组参数在 j≤83 处违反盒数界，只在 j≥84 段成立。斜率表（+4、+3、−4、−4、−1）不受影响，那是导数层的信息；但 C(1)=12 742.2、C(200)=6 992.7 这组绝对值不对应任何可行点。', after=0)
para('一般形式更清楚：两边都取首项，条件就是')
formula('2kς ≥ k·a_t　⇔　ς ≥ a_t/2，　ς → k/2（j 大）⇒　k ≳ a_t')
para('(III.70) 的真实内容是一条指数关系 k ≳ a_t，不是可以随手放过的常数项。')

heading('3　端点界的另一半：0 ≤ b_t ≤ W 是硬约束')
para('36 号只用了 x_k≥0，漏了源稿 4009–4010 行的“the last endpoint is x_k=−b_t with 0≤b_t≤W, since ν_k≥0”。取 b_t=1200 直接得 B=−212，被否决。合起来：')
formula('a_t + b_t ≤ a_t + W ≤ w + a_t ≤ a·rd_E')
para('首末行之和被体积管住。这条本身仍然“松”（a_t、b_t 是度数，a·rd_E 是实数尺度，量纲不同），松的原因见下一节。')

heading('4　真正的对撞：(a) 的下界撞 (d) 的上界（弱版本）')
para('(a) 给出 w ≥ ς(m) ≥ k/2；(d) 给出 w ≤ a·rd_E − a_t。两式一夹：')
formula('k/2 ≤ a·rd_E − a_t　⇒　a·rd_E ≳ k/2')
para('这一条是弱版本：它只调用了 (a) 与 (d)。38 号用 (b)(c)(d) 的链式形状把它加强为不含 (a) 的 a·rd_E ≥ 2k−2，常数大 4 倍；本节的推导与下表只作为对照保留。', after=0)
para('代入 k=x^{9/2}、a=x·b、rd_E=1：')
formula('b ≥ x^{3.5}/2 + 1/2　⇔　x^ε ≳ 3.5 ln x − ln 2')
para('闭式的来源就是这一行。数值阈值由二分求得，与闭式在 log₁₀ 上差 0.0——但闭式就是这条推导本身，不是独立验证。')

caption('表 2　窗口开启阈值 x₀(ε)（弱版本）')
table([
    ('ε', '0.10', '0.20', '0.30', '0.50'),
    ('x₀(ε)', '3.84×10²²', '2.35×10⁹', '2.84×10⁵', '4.17×10²'),
], widths=[3.0, 3.4, 3.4, 3.4, 3.4])

para('图 1 左为判据余量 log₁₀b − (3.5log₁₀x − log₁₀2) 过零，右为 x₀(ε)。', after=0)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Pt(0)
p.paragraph_format.space_before = Pt(6)
p.paragraph_format.space_after = Pt(2)
p.paragraph_format.keep_with_next = True
p.add_run().add_picture(PNG, width=Cm(15.5))

caption('图 1　(a)+(d) 的相容阈值（_probe_M1_dgeo.py / .png）')

para('读法三条：其一，指数 3.5=4.5−1，全部来自 k 的指数与 a 的指数之差，这不是估计，是两条输入相除的直接后果。其二，ε=0.1 时必须 x≥10²²；源稿只说“存在 x₀(ε)”，没说它有多大，这里给出量级——在 ε 小时，(d) 的可满足性完全靠 k 的 4.5 指数撑出来，构造本身不提供任何余量。其三，无坐标形式是 a·rd_E ≳ k/2，即“理想个数至少是秩的一半”，这是 (a)+(d) 唯一的实质内容，与几何无关。')

heading('5　订正清单')
para('订正一（对 36 号表 3）。该表参数在 j≤83 违反 (III.70)，属不可行点，已在该表下加表注，降格为“斜率方向演示”。')
para('订正二（对 36 号第 5 节）。加上 0≤b_t≤W 后窗口收紧为')
formula('m ≤ (1/2)·{[2(a·rd_E − a_t − b_t) − k]/(t+1) + 1}')
para('同组数（a·rd_E=2000、a_t=800、b_t=40、k=20、t=3）由 m≤298 收到 m≤288。')
para('订正三（对本文前身）。上一轮说“(d) 数值极松，本身不是缺口”——局部错。作为单独的不等式它确实松；但与 (a) 合起来不松，而且给出了 x₀(ε) 的量级。松的是常数，紧的是指数。')
para('订正四（对本文第 4 节）。k/2 这条按 38 号降为弱版本，主陈述改为 a·rd_E ≥ 2k−2（不依赖 (a)）。本节公式与表 2 保持原样，仅作对照。')

heading('6　边界：这还不是 (d) 的几何来源')
para('本探针只碰了数量预算。(d) 的形状（行长度等于极小式列次数、A±_ρ 的图表外观）来自 (E1)(E2) 的具体化，属 §I.7 第 5 项，仍未做。')
para('已经能说清的是：(d) 不是一条可以单独啃的不等式，它是构造在图表上的投影；能在组合层拿到的东西只有“预算是 a ≳ k/2”这一句。')

heading('7　未核')

caption('表 3　未核清单')
table([
    ('项', '状态'),
    ('§III.4 的 k 与 §I.5 的 k=x^{9/2} 是否同一个', '全部指数结论的支点；源稿只有 6025–6070 行字母表间接支持，无显式相等句'),
    ('Σx_i 取最大值 k·a_t', '最坏情形；实际 ≤(k−1)a_t−b_t，临界 ς* 略降，结论不变'),
    ('rd_E=1 归一化', '只影响常数 1/2，不影响 3.5'),
    ('阈值与闭式一致', '同源，非独立验证'),
], widths=[6.5, 9.0])

heading('8　证据索引')

caption('表 4　证据索引')
table([
    ('主题', '位置'),
    ('盒数界 (III.70)', '源稿 4013 行'),
    ('0≤b_t≤W', '源稿 4009–4010 行'),
    ('端点 (d) 四条', '源稿 3971–3972 行'),
    ('输入 (a)–(e)', '源稿 3957–3983 行'),
    ('ς、W、δ 定义 (III.65)', '源稿 3949–3953 行'),
    ('k=x^{9/2+O(ε)}', '源稿 §I.5，(I.25)(I.26) 一带，735–738 行'),
    ('rd_E 与 (6.3)', '源稿 2327–2330 行'),
    ('自检脚本与数据', '_probe_M1_dgeo.py / .json / .png'),
    ('前身', '36 号 §4、§5'),
], widths=[5.5, 10.0])

doc.save(OUT)
print('saved', OUT)