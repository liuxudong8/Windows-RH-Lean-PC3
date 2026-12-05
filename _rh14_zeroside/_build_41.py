# -*- coding: utf-8 -*-
"""生成 41 号 docx：e 与 u 的信息不相交（反解 (E1) 指数与 (III.66) 参数）"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\41_e与u的信息不相交.docx'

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
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('41 号　e 与 u 的信息不相交')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('反解 (E1) 的指数与 (III.66) 的参数：一条公式、1614 例核验、一条判词；订正 38 号第 8 节')
set_run_font(r, cn='楷体', size=12)

para('一句话：38 号第 8 节记为“未核”的那条换算并不存在，因为它要的东西不存在。(III.66) 本身就是那条换算，而它给出的结论是：e 的每个分量只含 v 的一阶差与一个水平项，u 完全不出现。所以 (E1)(E2) 在信息上不可能给出 (d)。')

heading('1　问题')
para('38 号第 8 节第一条写：38 号里 (E1) 的指数 e 与 u_i、v_i 的换算仍未接上，源稿缺过渡句。这里的“缺”是判断，不是事实。把 (III.66) 逐字抄下来，换算就在那里。')

heading('2　(III.66) 是分解式')
formula('x_i = u_i − (k + 1 − 2i)/2,　　y_i = v_i − (k − 2i)/2')
para('右边两条是固定阶梯 U_i、V_i，恰好是使 x ≡ y ≡ 0 的那两条，于是 u_i = U_i + x_i、v_i = V_i + y_i。阶梯自带间隙 U_i − V_i = V_i − U_{i+1} = 1/2，故')
formula('g_i = u_i − v_i = 1/2 + (x_i − y_i),　　h_i = v_i − u_{i+1} = 1/2 + (y_i − x_{i+1})')
para('严格交错加整数性等价于 x_i ≥ y_i ≥ x_{i+1}，这正是源稿 3987–3988 行。也就是说，(b)(c) 的全部内容就是把阶梯自带的 1/2 抬到 0。')

heading('3　反解公式')
para('A⁺ 的行长为 R_i = W + y_i + δ（1 ≤ i < k），而 e 是行长序列的差。约定先核：e = (2, 1, 1) 对应行长 (4, 2, 1)，H = 144，与 38 号所记一致。代入 y_i = v_i − (k − 2i)/2 得')
formula('e_i = v_i − v_{i+1} − 1　(1 ≤ i ≤ k − 2)')
formula('e_{k−1} = W + δ + v_{k−1} + (k − 2)/2')
para('三项读法。其一，前 k − 2 个分量只依赖 v 的一阶差，不含 W、不含 δ、也不含 u。其二，唯一的水平项是末位，装 W + δ。其三，u 只出现在可行域里——交错条件限制 v 的差能取多大——不进入 e 的表达式。')

heading('4　核验')
caption('表 1　三项数值核验')
table([
    ('核验项', '样本数', '反例'),
    ('公式（2）前 k − 2 项', '1614', '0'),
    ('e_i ≥ 0 自动成立', '5000', '0'),
    ('H 三因子闭式', '3', '0'),
], widths=[8.0, 4.0, 4.0])
para('样本取 k ∈ {4, 6, 8, 10}、t ∈ {1, 3, 5, 17}、j ≤ 4、W ≤ 30，随机造满足 x_i ≥ y_i ≥ x_{i+1} 的整数 x、y，只保留交错成立的实例。第二行说明 A⁺ 自动是 partition：y_i ≥ x_{i+1} ≥ y_{i+1} 使 y 非增，故 e_i = y_i − y_{i+1} ≥ 0。这不是额外假设，是 (b)(c) 的推论。')

heading('5　最小点')
formula('e = (0, …, 0, W + δ),　δ = (j − 1)t,　W = w − ς(j)')
para('v 是步长 1 的等差，前 k − 2 个分量全零。若把第 k 个 kernel 行长 W 也算作 A⁺ 的一行，则拆成 e_{k−1} = δ、e_k = W；两种拆法总和都是 (k − 1)(W + δ)，|λ| 不变。源稿只说“k − 1 of the rows”，未封口，此格标未核。H 因此有三因子闭式：')
formula('H(A⁺) = W! · ∏_{a=0}^{k−2} ∏_{b=0}^{W−1} (a + b + δ + 2) · ∏_{a=0}^{k−2} ∏_{c=0}^{δ−1} (a + c + 1)', size=11)
para('三例全等：log H = 2537.929511（W = 87，δ = 0）、2305.652760（W = 51，δ = 34）、3031.702574（W = 71，δ = 34），与逐格 hook 乘法一致。')

heading('6　判词')
para('(d) 约束的是端点 x₁ ≤ Δ 与 x_k = −b_t，即 u 的两端；而 e 的每个分量是 v 的一阶差或水平项，u 不出现。两条信息不相交。')
para('所以 38 号第 5–6 节的判词要从“未找到来源”升级为“不可能”：(E1)(E2) 在原理上给不出 (d)。这不是精度问题，是信息论问题。')

heading('7　订正')
para('一、38 号第 8 节第一条关闭。换算就是 (III.66)；缺的不是一句话，是它的类型——它是分解式，不是坐标。')
para('二、38 号第 8 节第二条（最小链在构造中是否可达）随 40 号撤稿失去意义，正文未改，此处一并作废。')
para('三、本系列上一轮给出的 (III.69) 余量 14.55 作废。那是用 log H ≥ (k − 1) log((W + δ)!) 这个粗下界算的，真实 log H 更大。按精确 hook 乘法，j = 1、W = 10 时 Σ h(ν_i) − log H = −62.652，而界只有 h(ν₁) = 13.026。尺寸侧在最小点有六七十的余量，不构成约束。')

heading('8　证据')
para('_probe_M1_invert_e.py、_probe_M1_invert_check.py；对照 _probe_M1_instance.py 与 _probe_M1_slack.py。')

doc.save(OUT)
print('saved', OUT)