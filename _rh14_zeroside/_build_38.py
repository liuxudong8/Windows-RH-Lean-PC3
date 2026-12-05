# -*- coding: utf-8 -*-
"""生成 38 号 docx：(E1)(E2) 具体化的边界与链式下界"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\38_(E1)(E2)具体化的边界与链式下界.docx'
PNG = r'C:\proj2\_rh14_zeroside\_probe_M1_chain.png'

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


def caption(text, before=4, after=4):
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


def notebox(text):
    t = doc.add_table(rows=1, cols=1)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tr = t.rows[0]
    trPr = tr._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:cantSplit'))
    cell = tr.cells[0]
    cell.width = Cm(15.5)
    p = cell.paragraphs[0]
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.25
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, cn='楷体', size=11, bold=True)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t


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
r = p.add_run('38 号　(E1)(E2) 具体化的边界，与一条不依赖 (a) 的链式下界')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('(d) 不在 (E1)(E2) 里；a_t+b_t ≥ 2k−2')
set_run_font(r, cn='楷体', size=12)

notebox('撤稿声明（40 号）。本文第 5 节的不等式 a_t+b_t ≥ 2k−2 不成立，第 6 节由它导出的强版本阈值与表 2 第 2 列一并作废。正确关系是恒等式 a_t+b_t = Σ(g_i+h_i) − (k−1) ≥ 0，且等号可达；反例即 (III.66) 的两个移位函数 u_i=(k+1−2i)/2、v_i=(k−2i)/2。错因：源稿 3987–3988 行只给弱不等式，本文把“链差 ≥ 0”读成了“链差 ≥ 1”。除第 5、6 节外，其余各节不受影响。')

para('一句话：把 (E1)(E2) 真正具体化之后，得到的是两台翻译机——(E1) 把 θ 提升的多项式翻成一个非负整向量 e，(E2) 把它的范数翻成 hook product 乘常数；两台机器都不产生关于 (d) 端点位置的任何信息。真正的新结果从 (b)(c)(d) 的链式形状里掉出来：a_t+b_t ≥ 2k−2，且不依赖 (a)。')

heading('1　为什么先要判定位')
para('上一轮把“剩下的”压在 (E1)(E2) 具体化上。这一步做完，判断要反过来：(E1)(E2) 不是 (d) 的来源，是 (d) 的下游。')

heading('2　(E1) 具体化：只有一个后缀和')
para('(E1)：每个 weight place 上，θ 提升里的多项式是两个 p_λ 在不相交变量上的乘积。而 (III.58) 给出')
formula('p_λ(X) = ∏_{i=1}^{s} det(X_{1:i,1:i})^{λ_i − λ_{i+1}}，　λ_{s+1} = 0')
para('记 e_i = λ_i − λ_{i+1}。第 j 列只出现在 i ≥ j 的那些因子里，故')
formula('λ_j = Σ_{i≥j} e_i')
para('行长就是指数向量的后缀和。用 s=3、e=(2,1,1) 展开验证：')

caption('表 1　(E1) 映射的验证（_probe_M1_chain.py）')
table([
    ('项', '值'),
    ('指数向量 e', '(2, 1, 1)'),
    ('逐列次数（符号展开）', '(4, 2, 1)'),
    ('后缀和公式 Σ_{i≥j} e_i', '(4, 2, 1)'),
    ('一致', '是'),
    ('总次数 / Σ_j λ_j', '7 = 2+2+3 / 7'),
    ('H(A⁺)', '144'),
], widths=[7.0, 8.5])

para('所以 (E1) 的“具体化”只有一句：一个关于 θ 提升的存在性命题，被还原成一个非负整向量 e。图 A⁺ 不是几何对象，是 e 的后缀和。')

heading('3　(E2) 具体化：范数等于 hook product 乘常数')
para('(E2) 给 TT* = λI，(III.62) 给')
formula('λ = [E₀ /(D_S·D_Sc)] · D₀·M₀ · ∏_ρ H(A⁺_ρ)H(A⁻_ρ)J_ρ')
para('而 (III.59) 已经是一个精确等式而非估计：‖p_λ‖²_G = H(λ)。于是')
formula('范数 = hook product × 常数，　常数由 (E3)(E4) 压住')
para('(E1) 定形状，(E2) 定形状的范数。两条合起来只做翻译，不产生新的约束。')

heading('4　(d) 为什么不在里面')
para('(d) 说的是 x₁ = a_t、x_k = −b_t，即图形两端的位置。(E1) 只决定形状的列计数（一个后缀和），(E2) 只决定形状的范数（一个 hook product）。两端的位置来自 u_i、v_i，那是构造数据（Lean：originRow、origin_interlace），属 §I.7 第 5 项“极小式次数显式”那一格。')
para('一句话：(E1)(E2) 回答“给定构造，图形与范数是什么”；(d) 回答“构造把图形放在哪”。前者是映射，后者是数据。')

heading('5　链式合成：a_t+b_t ≥ 2k−2（已撤稿，见 40 号）')
para('本节结论已撤稿，以下保留原推算以备对照。错误定位见 40 号第 4 节：源稿只给弱不等式，本节把“链差 ≥ 0”当成了“链差 ≥ 1”。')
para('(b) 严格交错、(c) 整数性、(d) 端点，三者合起来把 x 与 y 串成一条链（源稿 3987–3988 行已给前半）：')
formula('x₁ ≥ y₁ ≥ x₂ ≥ y₂ ≥ … ≥ y_{k−1} ≥ x_k')
para('2k−1 个节点、2k−2 条链，节点全是整数（(c) 明写 ς、x_i、y_i 为整数），故每条链差至少 1：')
formula('a_t + b_t = x₁ − x_k ≥ 2k − 2')
para('最小链（全链差 = 1）确实可达，见图 1 右。')

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Pt(0)
p.paragraph_format.space_before = Pt(6)
p.paragraph_format.space_after = Pt(2)
p.paragraph_format.keep_with_next = True
p.add_run().add_picture(PNG, width=Cm(15.5))

caption('图 1　左：强/弱两个阈值的对比；右：k=6 的最小链，a_t+b_t=2k−2')

para('再叠 (e) 的两条：0 ≤ b_t ≤ W = w − ς ≤ w 与 w + a_t ≤ a·rd_E，得')
formula('a_t + b_t ≤ w + a_t ≤ a·rd_E　⇒　a·rd_E ≥ 2k − 2')
para('代入 k = x^{9/2}、a = x·b、rd_E = 1：')
formula('b ≥ 2x^{3.5} − 2/x')
para('这条不依赖 (a)。全部来自 (b)(c)(d)(e)，四项都是源稿标注为 [quoted] 的输入。')

heading('6　常数几乎无用（本节已撤稿，见 40 号）')
para('本节随第 5 节一并撤稿，强版本既不存在，强弱对照即无对象；以下保留原推算以备对照。')
para('原推算：强版本与弱版本（37 号）的常数差 4 倍，阈值只动 10%–21%：')

caption('表 2　两个版本的阈值 x₀(ε)（第 2 列已撤稿）')
table([
    ('ε', '强：b ≥ 2x^{3.5}', '弱：b ≥ x^{3.5}/2', '比值'),
    ('0.10', '—（撤稿）', '3.840×10²²', '—'),
    ('0.20', '—（撤稿）', '2.345×10⁹', '—'),
    ('0.30', '—（撤稿）', '2.841×10⁵', '—'),
    ('0.50', '—（撤稿）', '4.171×10²', '—'),
], widths=[2.6, 4.4, 4.4, 2.4])

para('决定一切的是指数 3.5 = 4.5 − 1，不是常数。这一点 37 号已经说过，这里给的是量化确认：把常数改 4 倍，x₀ 只挪两成；把指数从 3.5 改成 3，阈值要挪几十个数量级。')

heading('7　订正清单')
para('订正一（对 37 号第 4 节）。a·rd_E ≳ k/2 降为弱版本，仅作“只用 (a)(d) 能到哪”的对照；主陈述改为 a·rd_E ≥ 2k−2，且不依赖 (a)。')
para('订正二（对 36 号第 3 节）。δ ≥ 0 在 R_i ≥ ν_{i+1} 里没有起作用：该不等式等价于 y_i ≥ x_{i+1}，由交错白送。δ 只买常数余量，不买不等式。')
para('订正三（对本文前身）。上一轮把 (E1)(E2) 当作 (d) 的几何来源，定位错；它是下游。')

heading('8　未核')

caption('表 3　未核清单')
table([
    ('项', '状态'),
    ('e（(E1) 的指数）与 u_i、v_i（(III.66)）的换算', '两者之间缺“e 由 u、v 决定”的原文；这是离 (d) 最近的一格'),
    ('最小链（全链差 = 1）在构造中是否可达', '只证了它满足 (a) 以外的全部输入'),
    ('整数性与半整数移位 (k+1−2i)/2 的配平', 'x_i 为整数与 u_i 的半整数移位并存，须有配平关系，未核'),
    ('随机搜索只到 20000 次', '最小跨度实测 11（理论下界 10），与下界相容，非独立证明'),
], widths=[6.7, 8.8])

heading('9　证据索引')

caption('表 4　证据索引')
table([
    ('主题', '位置'),
    ('(E1) 两项分解', '源稿 3829–3830 行'),
    ('(E2) Rallis 内积与 λ', '源稿 3832–3835 行'),
    ('p_λ 与 ‖p_λ‖²_G = H(λ)', '源稿 (III.58)(III.59)，3797–3813 行'),
    ('λ 的标量式 (III.62)', '源稿 3872–3874 行'),
    ('A±_ρ 的行长定义', '源稿 3862–3863 行'),
    ('x_i ≥ y_i ≥ x_{i+1}', '源稿 3987–3988 行'),
    ('(b)(c)(d)(e) 四条输入', '源稿 3964–3982 行'),
    ('整数性声明', '源稿 3966–3969 行'),
    ('探针与数据', '_probe_M1_chain.py / .json / .png'),
    ('前身', '37 号 §4、36 号 §3'),
], widths=[5.5, 10.0])

doc.save(OUT)
print('saved', OUT)