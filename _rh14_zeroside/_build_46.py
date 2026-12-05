# -*- coding: utf-8 -*-
"""生成 46 号 docx：+1 系数即主项——一次泛函的判死"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\46_(+1)系数即主项.docx'
FIG = r'C:\proj2\_rh14_zeroside\_probe_46_coeff.png'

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


def figure(path, width_cm=15.0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(6)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.0
    pf.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Cm(width_cm))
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
r = p.add_run('46 号　+1 系数即主项：一次泛函的判死')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('(I.29) 的系数不是展开式的选择，是支撑条件的唯一解')
set_run_font(r, cn='楷体', size=12)

para('一句话：45 号把出口指向“换权重”，本轮把这条出口也算掉了。(I.29) 里 G 的系数 +1 不是展开式的产物，是“非负 + 支撑”在 2×2 特征群上的唯一解——穷举十六个支撑，只有空集的平凡特征系数为零，而空集什么也不测。更深一层：平凡特征系数就是主项系数；把它置零，等于宣布主项为零，此时被测量的量已不是 ψ(x) − x。所以不是“ζ 避不开”，是“主项删不掉”。')

heading('1　问题')
para('45 号的判词是：(M) 与 RH 的等价来自代数而非估计，出口只能是换恒等式，而障碍是 (1+χ_q)(1−χ_d) 展开必让 ζ 以系数 +1 出现。本轮把这句话做成可判定的形式，问三个具体问题。')
para('一，这条恒等链能不能被独立复现？不能复现的判词不算判词。', indent=True)
para('二，+1 是“某种展开方式”的产物，还是“支撑条件”的强制？前者换写法即可，后者换不掉。', indent=True)
para('三，如果把它置零，损失的是什么？是一个可忽略的项，还是主项本身？', indent=True)
para('三个问题的答案分别是：能、强制、主项。')

heading('2　复现：恒等链独立验证通过')
para('取源稿自己的小例（q = 3，d = 23，N = 16，n = 4，t = [1]，x = 1000，b = 10，a = 10⁴），用独立实现重算八格在两个尺度上的 S_i。结果与 (II.19) 逐位相符。')
caption('表 1　八格的 S_i(y) 复现（本算 / 源稿 II.19）')
table([
    ('格', 'S(10³) 本算', 'S(10³) 源稿', 'S(2×10⁵) 本算', 'S(2×10⁵) 源稿'),
    ('(0,[1])', '523.602', '523.602', '230456.699', '230456.699'),
    ('(0,[3])', '224.352', '224.352', '178879.838', '178879.838'),
    ('(0,[5])', '1441.249', '1441.249', '418604.451', '418604.451'),
    ('(0,[7])', '417.613', '417.613', '224057.714', '224057.714'),
    ('(1,[1])', '291.947', '291.947', '190566.123', '190566.123'),
    ('(1,[3])', '694.308', '694.308', '264017.194', '264017.194'),
    ('(1,[5])', '578.281', '578.281', '250761.014', '250761.014'),
    ('(1,[7])', '737.266', '737.266', '284065.998', '284065.998'),
], widths=[2.6, 3.4, 3.4, 3.8, 3.8], aligns=[C, R, R, R, R])
para('十六个数的最大偏差为零。四份 excess 同样精确复现：', before=4)
caption('表 2　四个平移的 P 与 P − M')
table([
    ('u', 'P', 'P − M'),
    ('[1]', '95461.6156', '17.1520'),
    ('[3]', '95812.6718', '368.2081'),
    ('[5]', '95315.2090', '−129.2546'),
    ('[7]', '95239.8106', '−204.6531'),
], widths=[3.0, 6.0, 6.0], aligns=[C, R, R])
para('均值 12.8631，与源稿一致；(10/8)·R_{3,23}(1000) = 8.6796，与“特异格贡献 8.679631”一致。这条链是恒等，没有误差项，确认无误。这也意味着：本轮的判词不建立在任何数值拟合之上。', before=4)

heading('3　穷举：十六个支撑，只有空集给零')
para('把权重看作由 χ_q、χ_d 生成的 2×2 群上的函数，四个类对应 (χ_q, χ_d) 的四种取值。平凡特征的系数就是权重在四类上的平均：')
formula('a₁ = (1/4) Σ_{g∈{±1}²} w(g)', size=11)
para('对十六个支撑逐一计算，结果是整齐的：')
formula('a₁ = |S| / 4 ,　　a₁ = 0  ⇔  S = ∅', size=11)
caption('表 3　按支撑大小分组，a₁ 的取值')
table([
    ('|S|', '0', '1', '2', '3', '4'),
    ('a₁', '0（唯一例外）', '0.25', '0.50', '0.75', '1.00'),
], widths=[3.0, 3.8, 2.6, 2.6, 2.6, 2.6], aligns=[C, C, C, C, C, C])
para('十五个非空支撑的 a₁ 全部为正。源稿实际用的支撑是单点 (χ_q = 1, χ_d = −1)，其四个系数为', before=4)
formula('(a₁, a_q, a_d, a_qd) = (1/4, 1/4, −1/4, −1/4)', size=11)
para('归一化后恰为 (1, +1, −1, −1)。也就是说，(I.29) 的系数结构不是作者选了一种展开，而是“非负 + 单点支撑”这个条件在特征基下的唯一表示。换任何等价写法，只要仍是非负且只在那一类上取正，系数就是这组。')
figure(FIG, 15.0)
caption('图 1　左：十六个支撑的 a₁（只有 S = ∅ 为零）；右：四和项在两个尺度的有符号取值，R 为代数相加结果', keep=False)
para('左图是关于“能不能避开”的回答：除空集外没有零。右图是关于“避开了会怎样”的回答，见第 4 节。')

heading('4　判读：a₁ 就是主项系数')
para('这是本轮唯一实质的新论点，值得单独说清。')
para('a₁ 是权重对常数函数的平均。而常数函数在显式公式里对应的是主项——即 x 项（更准确地说，是 y·(L′/L 的极点系数)，对 ζ 就是 y）。所以：')
formula('a₁ = 0　⇔　w ⟂ 1　⇔　主项为零', size=11)
para('把 +1 置零，不是“把 ζ 从式子里摘出去”，是“宣布主项为零”。而被 (M) 约束的量是 ψ(x) − x 这一类“减掉主项后的余项”。主项既被置零，这个减法就没有被减数，剩下的表达式与素数分布不再有 x 量级的关系——它测的是别的东西。')
para('数值上看得见这件事的规模。用源稿 (II.24) 的四和项：')
caption('表 4　把 G 的系数由 +1 改为 0 的后果')
table([
    ('尺度', 'G', 'R（系数 +1）', 'R（系数 0）', '差额'),
    ('y = 10³', '1.531', '6.944', '5.412', '1.531'),
    ('y = 10⁶', '11.040', '749.850', '738.810', '11.040'),
], widths=[3.2, 3.0, 4.0, 4.0, 3.0], aligns=[C, R, R, R, R])
para('差额恰等于 G 本身——这是同义反复，但它把“删不掉”量化了：在 y = 10³ 这组小参数上，G 占 R 的 22%；到 y = 10⁶ 降到 1.5%，却始终是正的一份，且量级随 √y 走。', before=4)
para('所以 44 号、45 号一路说的“G 的系数是 +1”要改一个说法：那个 +1 就是 x 的系数。它不是符号约定，是主项。')

heading('5　两条出口，各自更贵')
para('既然在一个一次（对权重线性）的泛函里，平凡特征系数恒等于主项系数，而主项非零，那么“换权重”这条出口在一个条件下被彻底关闭：')
para('命题（本轮判死）。设 w 在 2×2 特征群上非负且不恒为零，则其平凡特征系数 a₁ > 0。故任何以 w 为权、以特征展开为求值手段的一次型论证，其表达式中必含系数非零的 G。', indent=True)
para('要绕开，只有两条路，且都不便宜。')
para('第一条，把泛函做成二次的。目标以平方出现，a₁ 的问题就不存在——这正是 Weil 正性的形状：Σ_ρ |f̂(ρ)|² ≥ 0，零点以二次形式进入，符号成为内容。代价：Alpöge 的装置是一次型，它不可能是 Weil 正性的实现。这条结论独立于 RH，且反过来解释了整篇论文为何必须假设目标——不是作者疏忽，是泛函的阶数决定的。', indent=True)
para('第二条，离开特征框架。筛法权重（Selberg、Buchstab）确实没有 +1，但它同时毁掉双尺度结构：Estimate C 成立的前提是“其余格子被推到 exp(x^{ε/3}) 尺度”，而那个推法靠的正是乘 χ_q、χ_d 把素数分格。没有格子就没有尺度分离，剩下的是纯筛法上界，撞上奇偶问题——筛法分不清“一个素数”与“两个素数之积”。', indent=True)
para('两条路都不是“再改一处”能走通的。至此，45 号提出的那条出口，判死。')

heading('6　订正：M 的三处系数 a')
para('复现过程中发现 txt 副本的第四处转写错误。txt 的 (4.2) 与 (II.14) 写作')
formula('M = a log a − (1 − γ + c_χd − ⟨log w⟩)', size=11)
para('按字面代入 a = 10⁴ 得 92103.73，与源稿的 95444.4636 差 3341。由 (5.1)(5.2) 反推——S_i(y) = μ y log y + C_i y + R_i，μ = 1/(2n) = 1/8，Σ_i w_i S_i(a/w_i) 展开后 μ·8 = 1——三处都必须带系数 a：')
formula('M = a log a − a(1 + γ − c_χd) − a⟨log w⟩', size=12)
para('代入得 95444.4636，与源稿完全吻合。所以丢的是三个 a，不是数值错。这条与 44 号记录的三处（(I.30) 的外层因子与 x·m/k、密度条件的 1/2、例子里的 a = 10⁴）并列，是该副本的第四处。')

heading('7　判词与未核')
para('判词三句。')
para('一，(I.29) 的系数是支撑条件的唯一解，穷举十六个支撑，只有空集使平凡特征系数为零。', indent=True)
para('二，那个系数就是主项系数。置零等于取消主项，此时被测量的量不再是 ψ(x) − x。所以“避开 ζ”这个提法本身是错置的。', indent=True)
para('三，因此一次型论证不可能避开目标；这条路的关闭不是规模问题，是阶数问题。要动，必须换成二次泛函（Weil 正性），或彻底离开特征框架（并承担奇偶问题）。', indent=True)
para('未核三项，明确标出。')
para('一，二次泛函这条路只给了形状，未给任何具体构造；Alpöge 的格构造能否被“平方”成某个正定形式，未试。', indent=True)
para('二，奇偶问题对“离开特征框架”一条的阻断，是引用既有常识，未在本装置上重证。', indent=True)
para('三，表 1 的复现只在小参数（x = 10³、10⁵ 量级、q = 3、d = 23）上做过；源稿参数（m ≈ √x、k ≈ x^{9/2}、n ≈ x²⁺⁸ᵋ）远超可算范围，未做。', indent=True)
para('支撑材料：_probe_46_coeff.py（探针）、_probe_46_coeff.json（原始数据）、_probe_46_coeff.txt（运行日志）、_probe_46_coeff.png（图 1）。')

doc.save(OUT)
print('saved', OUT)