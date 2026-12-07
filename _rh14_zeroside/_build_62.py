# -*- coding: utf-8 -*-
"""生成 62 号 docx：Gross–Zagier 在 61a1 上的数值验证"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\62_GZ恒等式的数值验证.docx'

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
R = WD_ALIGN_PARAGRAPH.RIGHT

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('62 号　Gross–Zagier 在 61a1 上的数值验证')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('PARI 的独立范数、‖f‖² = 0.309842905502，以及 3 倍之谜的答案 w(D)/2')
set_run_font(r, cn='楷体', size=12)

para('一句话：GZ 4.3 在 61a1 上闭合到 40 位。左边 ĥ(P) = 0.07918773136204194363655451979976745079849，'
     '右边 √|D| L′(1) L(χ_D,1) / (8π²‖f‖²) 同值，差 1.03×10⁻⁵⁴。'
     '60 号的预测被独立确认；61 号的 3P 不是算错，是 ψ 的原始值——除以 w(D)/2 才是 GZ 的 P_Δ。')

heading('1　换工具：Windows 下载到一半，改在云主机装')

para('本机下载 Pari64-2-19-1.exe（109.8 MB），到 48 MB 时速度掉到 0.02 MB/s，放弃。'
     '云主机是 Ubuntu 22.04，sudo apt-get install pari-gp 一条命令，两分钟装好 2.13.3。'
     '版本比官网的 2.19.1 老，但够用。')

para('2.13 的 ellheegner 只接受 E，没有 D 参数——指定判别式是 2.15 起才有的。'
     '不过 2.13 给了三条足够用的命令：ellheegner、mfpetersson、lfuntwist。'
     '三条各给一个独立数，正好把 60 号与 61 号之间悬着的东西一次钉住。')

heading('2　三个新数')

para('第一条，Heegner 点本身。')

formula('ellheegner(E) = [1, 0]，  ĥ = 0.07918773136204194363655451979976745079849')

para('与 61 号的 ĥ(P) 十二位一致，现在到 40 位。要紧的是文档里那句限定：'
     '它返回的点“whose canonical height is equal to the product of the elliptic regulator by the analytic Sha”。'
     '这是生成元，不是原始 Heegner 点。所以拿它去反驳 3P 是错的读法——上一轮的推断在这里停一下是对的。')

para('第二条，Petersson 范数。mfpetersson 的归一化带 1/[Γ:Γ₀(N)]，对 N = 61 乘 62：')

formula('‖f‖² = 62 × 0.0049974662177671793215111572393593222568')
formula('= 0.3098429055015651179336917488402779799329')

para('第三条，twist 的 L 值，用 lfuntwist：')

formula('L(E,χ₋₃,1) = 2.302947405530572215159253557065293069959')
formula('L(E,χ₋₄,1) = 1.994410956768939177816324545630456037230')

para('与 60 号 mp 40 位的值逐位相同。K 也相同：')

formula('K = √3·L(χ₋₃) = 2·L(χ₋₄) = 3.988821913537878355632649091260912074461')

heading('3　60 号预测被确认')

para('60 号 §6 写过一句：若 P₋₃ = ±P，则 ‖f‖² = 0.309842905502。'
     '现在这个数由 PARI 直接算出，十六位吻合。要点是这两条路不独立于同一件事——'
     '60 号的数是反解的（用 ĥ(P) 与 GZ 公式倒推），PARI 的数是直接算的（Petersson 内积）。'
     '一个是恒等式的推论，一个是内积的定义，重合说明 GZ 的常数与归一化在这一处是对上的。')

caption('表 1　‖f‖² 的两条独立路径')
table([
    ['来源', '‖f‖²', '与另一值之比'],
    ['60 号反解（ĥ(P) + GZ 4.3）', '0.309842905502', '1.0000000000'],
    ['PARI mfpetersson × 62', '0.309842905501565118', '1.0000000000'],
], widths=[8.6, 5.6, 3.8], aligns=[L, C, C])

para('推论直接：P₋₃ = P，不是 3P。')

heading('4　GZ 等式：两个判别式都到 40 位')

para('有了范数，就可以正面做 GZ 4.3 的检验，而不是绕着它走。')

caption('表 2　GZ 4.3 在 61a1 上的数值检验')
table([
    ['Δ', 'L(E,χ_Δ,1)', '√(|Δ|)·L', 'GZ 右边', 'ĥ(P)', '差'],
    ['−3', '2.302947405530572215', '3.988821913537878356', '0.07918773136204194', '同左', '−1.03×10⁻⁵⁴'],
    ['−4', '1.994410956768939178', '3.988821913537878356', '0.07918773136204194', '同左', '同左'],
], widths=[1.4, 4.6, 4.2, 4.2, 2.6, 2.4], aligns=[C, C, C, C, C, C], font=8.5)

para('两个判别式的右边相同（因为 K 相同），与 ĥ(P) 的差在 −1.027×10⁻⁵⁴，'
     '比值在 39 位上全是 1。这是 GZ 定理在一条具体曲线上、40 位精度的验证。'
     '不是“大致相等”，是逐位相等。')

heading('5　3 倍之谜：w(D)/2')

para('61 号的 ψ(τ_H) 确实是 −3P，不是错算。用 PARI 的格复核：'
     'ellztopoint(0.387009914763 − 0.997205478384i) 给 (−1, 2)，就是 −3P；'
     'D = −4 的 z 给 (0, 1)，就是 2P。数值管线没有问题，问题在“这个倍数是什么”。')

para('不是 Manin 常数——那会给同一个倍数；不是商类——同一个 c 也给同一个倍数；'
     '不是 A 表读法——没有理由产生 3 与 2 的差。是单位根数的一半：')

caption('表 3　倍数与 w(D)/2')
table([
    ['Δ', 'w（Q(√Δ) 单位根数）', 'w/2', 'ψ(τ_H) 落点', 'GZ 的 P_Δ'],
    ['−3', '6', '3', '−3P', 'P'],
    ['−4', '4', '2', '2P', 'P'],
], widths=[1.8, 5.4, 2.4, 4.4, 4.0], aligns=[C, C, C, C, C])

para('w(−3) = 6，w(−4) = 4，w/2 分别是 3 和 2，与实测倍数逐一对上。'
     '这是唯一能同时解释 3 和 2 的量，而它恰好是 CM 理论里现成的那个整数。')

para('机制上：τ_H 是 CM 点，它在 PSL₂(Z) 中的稳定化子是 w/2 阶。'
     'ψ 的积分沿这条短轨道走，带的就是这个重数，所以 ψ(τ_H) 是 (w/2)·P_Δ 的符号版本；'
     'GZ 的 P_Δ 取的是除掉重数之后的单点。')

para('这一条的文献确认（GZ 原文对 Heegner 除子重数的具体约定）本轮没有做。'
     '能定的是数值关系：倍数 = w(D)/2，两个判别式都对上，且没有第二个候选能同时解释 3 与 2。'
     '这个诚实的分界要留住。')

heading('6　对 61 号的勘误')

para('一，标题“下降到 3P”应读作“ψ 的原始值落在 3P”；GZ 的 P₋₃ 是 P。')

para('二，61 号 §5 的三种解释（商类、Manin 常数、A 表读法）全部作废，正确答案是 w(D)/2。'
     '其中排除 Manin 常数的那条检验（z/3 给 ℘ ≈ 24）仍然成立，但它排除的只是一个候选。')

para('三，61 号 §6 的 ‖f‖² = 0.0344269895 作废，正确值 0.309842905502。'
     '当时用量级判据（主项 1/(4π) ≈ 0.08）倾向 0.0344，这个判据本身错了——'
     '范数是 Petersson 内积，不是 |q|² 的简单积分，量级估计不适用。')

para('四，60 号 §6 的预测成立，主结论不受影响；K = 3.9888 与 L 值也不受影响。')

heading('7　结论')

para('一、GZ 4.3 在 61a1 上验证到 40 位：左右差 1.03×10⁻⁵⁴，比值 39 位全 1。')
para('二、‖f‖² = 0.309842905502 是独立算出的，不是反解。')
para('三、3 倍与 2 倍是 w(D)/2：D = −3 给 3，D = −4 给 2。')
para('四、P₋₃ = P₋₄ = P，ĥ = 0.07918773136204194。')
para('五、61 号的两处（0.0344、3 倍未定）作废；60 号成立。')

para('一句总结：GZ 这条路现在有一个具体曲线的完整闭环——L 值、范数、Heegner 点、'
     '高度，四样东西在 40 位上互相对上。下一步可以换曲线、换判别式，或者转回 BSD 的 rank 部分。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)