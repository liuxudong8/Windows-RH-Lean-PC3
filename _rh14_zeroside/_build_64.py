# -*- coding: utf-8 -*-
"""生成 64 号 docx：43a1 的第四个例子与 w/2 的第一个反例"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\64_43a1与w2的第一个反例.docx'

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
r = p.add_run('64 号　43a1：第四个例子与 w/2 的第一个反例')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('GZ 在四个判别式上闭合到 10⁻⁵⁹；但 Δ = −19 给 2 倍，w(−19)/2 = 1')
set_run_font(r, cn='楷体', size=12)

para('一句话：43a1 和 37a1 一样干净（torsion 平凡、Tamagawa = 1、a₄₃ = −1），'
     'GZ 在四个判别式上闭合到 10⁻⁵⁹。但 w/2 规则在 Δ = −19 上失效：ψ 落 2P，倍数 2，'
     '而 w(−19)/2 = 1。九个点里八个对、一个错，这一条错得很干净，不能糊过去。')

heading('1　先把认账的话说完')

para('上一轮我建议“挑一条 c_p ≠ 1 或 torsion 非平凡的曲线”，然后选了 43a1。这个推荐是错的：'
     '43a1 的 torsion 是平凡的（1），Tamagawa 积是 1，a₄₃ = −1，和 61a1、37a1 同一类别。'
     '它并不比 37a1 脏，用它测不出归一化常数在非平凡情形下的行为。')

para('它仍然值得跑，理由换了：43 ≡ 3 mod 4，所以 Δ = −4 在 Q(√−43) 中不分裂，'
     '能测的判别式集合与 37a1 互补——37a1 只能给 w/2 = 3 和 2，43a1 能给 w/2 = 3 和 1，'
     '而且它的 Δ = −19 是一个谁都没测过的新点。结果正是这个新点出了问题。')

heading('2　曲线与 GZ 等式')

formula('E: y² + y = x³ + x²，  N = 43，  Δ = −43，  j = −4096/43 = −95.26')

para('周期 Ω = 5.4686895299675838，ω₂ = 2.7343447649837919 − 1.3631824181704336 i。'
     '生成元与倍点：P = (0,0)，2P = (−1,−1)，3P = (1,−2)，4P = (2,3)。')

formula('‖f‖² = 44 × 0.0085833105668414590 = 0.3776656649410241868052887817997378026730')
formula('L′(E,1) = 0.3435239746184782306180711639217374428040')
formula('ĥ(P) = 0.06281650708748764926570879146696868631899')

caption('表 1　GZ 4.3 在 43a1 上的四个判别式')
table([
    ['Δ', '√(|Δ|)·L(E,χ_Δ,1)', 'GZ 右边', '与 ĥ(P) 之比', '差'],
    ['−3', '5.452729672681734386', '0.062816507087487649', '1.000000000', '3.98×10⁻⁵⁹'],
    ['−7', '5.452729672681734386', '0.062816507087487649', '1.000000000', '5.97×10⁻⁵⁹'],
    ['−8', '5.452729672681734386', '0.062816507087487649', '1.000000000', '5.97×10⁻⁵⁹'],
    ['−19', '21.81091869072693754', '0.251266028349950597', '4.000000000', '—'],
], widths=[1.6, 6.2, 4.6, 3.2, 2.8], aligns=[C, C, C, C, C], font=8.5)

para('前三行和 61a1、37a1 完全一样：√|Δ|·L 是同一个数，GZ 右边就是 ĥ(P)。'
     '第四行不一样——√19·L 恰好是前者的四倍，右边是 4ĥ(P)，比值精确到四十位都是 4。')

heading('3　ψ 管线：四个落点')

caption('表 2　43a1 上四个判别式的 ψ 落点')
table([
    ['Δ', 'τ_H', 'ψ(τ_H)', '落点', 'w/2', '倍数'],
    ['−3', '(−13+i√3)/86', '0.8740363743', '(1,−2) = 3P', '3', '3 ✓'],
    ['−7', '(−37+i√7)/86', '−1.5315510519', '(0,0) = P', '1', '1 ✓'],
    ['−8', '(−32+i√8)/86', '−1.2027937131 − 1.3631824182 i', '(0,−1) = −P', '1', '1 ✓'],
    ['−19', '(−29+i√19)/86', '−0.3287573388 − 1.3631824182 i', '(−1,−1) = 2P', '1', '2 ✗'],
], widths=[1.4, 3.6, 6.4, 3.4, 1.6, 1.8], aligns=[C, C, C, C, C, C], font=8.5)

para('Δ = −19 这一行是反例。ψ 与 z(2P) 的差是 −ω₂，误差 10⁻³⁸，是格向量，'
     '所以模 Λ 之后就是 2P，不是 P。倍数 2，而 w(−19) = 2，w/2 = 1。')

para('注意 (0,−1) 这一行：它是 (0,0) 的负点，模 Λ 之后与 P 同一点，'
     '所以 Δ = −8 是倍数 1，没有问题。Δ = −7 直接给原点，也没有问题。')

heading('4　把反例钉死：三条曲线的同一个 Δ = −19')

para('要排除“43a1 的 L 值算错”这种可能，把同一条判别式放到另外两条曲线上。')

caption('表 3　Δ = −19 的三方对照')
table([
    ['曲线', 'kronecker(−19, N)', '√19·L(E,χ₋₁₉,1)', '倍数'],
    ['61a1', '+1（分裂）', '3.9888219135378784（= K）', '1'],
    ['37a1', '−1（惰性）', '0', '—'],
    ['43a1', '+1（分裂）', '21.8109186907269375（= 4K）', '2'],
], widths=[2.4, 4.4, 7.2, 2.8], aligns=[C, C, C, C])

para('61a1 的 √19·L 与它的 K = √3·L(χ₋₃) 逐位相同，倍数 1，规则成立。'
     '37a1 的 −19 是惰性，L 恒等于 0，这一档没有信息。'
     '43a1 的 √19·L 是 4K，倍数 2，规则不成立。')

para('所以问题不在“Δ = −19 这个判别式”，而在“43a1 上的 Δ = −19”。'
     '同一个判别式，换一条曲线就恢复正常，这排除了判别式本身的特殊性。')

heading('5　反例的定位：三个排除与一个嫌疑')

para('排除了分裂性。Δ = −7、−8 在 43 上也分裂（kronecker 都等于 +1），倍数都是 1；'
     '只有 −19 给 2。所以不是“N splits 就多一倍”。')

para('排除了类数。−7、−8、−19 的类数都是 1，Heegner 点都是唯一一点，倍数却是 1、1、2。')

para('排除了“Heegner 点有多个”。43 是素数，a 只能取 43，b 在 172 内只有 b = 29 一个解，'
     '所以 τ_H 唯一，P_Δ 只含一个点。')

para('剩下的嫌疑只有一条：43 和 19 都是 Heegner 数（类数 1 的判别式），'
     '而且 43 在 Q(√−19) 中分裂。同时满足“N 是 Heegner 数、|D| 是 Heegner 数、N 在 Q(√D) 中分裂”的'
     '素数对很少，43 与 19 是其中最容易碰到的一对。')

para('一个旁证：43 在二次型 x² + xy + 5y² 下的表示是')

formula('43 = (−2)² + (−2)(3) + 5·3² = 4 − 6 + 45')

para('y = 3，不是最小的 y = 1。而 61 的表示是 61 = 7² + 7·1 + 5·1²，y = 1。'
     '“表示需要 y > 1”与“倍数翻倍”之间是否真有关系，本轮没有证明，只记下这个巧合。')

heading('6　结论')

para('一、GZ 4.3 在 43a1 上闭合到 10⁻⁵⁹，四个判别式里三个与 ĥ(P) 逐位相等。')
para('二、‖f‖² = 0.3776656649410242、L′(1) = 0.3435239746184782，都是独立算出的。')
para('三、ψ 落点：−3 → 3P、−7 → P、−8 → −P、−19 → 2P。')
para('四、倍数 3、1、1、2，w/2 是 3、1、1、1。第九个点错了，w/2 不是最终规则。')
para('五、反例只在 43a1 的 −19 上出现，换曲线就消失，所以不是判别式本身的问题。')
para('六、43a1 并不脏，脏情形仍未测。')

para('把话说直：前两轮 w/2 五个点全对，这一轮第四个例子就打了一个。'
     '现在能说的只是“w/2 在一般情形下成立，在 43 与 19 这种双 Heegner 情形下失效”。'
     '要把这句变成定理，得先弄清 −19 的 2 倍到底从哪来，而这一轮没有做到。')

heading('7　穷尽检验：y 假说被否，43a1 上没有可测点了')

para('Δ = −51、−55、−20 这几个分裂点在 43a1 上的类数都是 2 或 4，'
     'Heegner 点不止一个，ψ 是它们的 trace，不落在 E(Q) 上——'
     '实测落点分别是 (0, 1)、(3.56, −8.12)、(0.41 + 2.11 i)，'
     '前两个不在曲线上，第三个不是实点。'
     '所以 h > 1 的判别式做不了单点倍数检验。')

para('能做单点检验的只有 h = 1 且 (D, N) = 1 的判别式，43a1 上恰好四个：'
     '−3、−7、−8、−19。加上 D = −43（h = 1，但 N | D，GZ 的互素条件被破坏），'
     '一共五个点，全部跑完。')

caption('表 4　43a1 上全部 h = 1 判别式')
table([
    ['Δ', '43 的型表示 y', 'ψ 落点', '倍数', 'w/2', '判定'],
    ['−3', '1（6²+6+1）', '3P = (1,−2)', '3', '3', '✓'],
    ['−7', '2（5²+10+8）', 'P = (0,0)', '1', '1', '✓'],
    ['−8', '3（25+18）', '−P = (0,−1)', '1', '1', '✓'],
    ['−19', '3（4−6+45）', '2P = (−1,−1)', '2', '1', '✗'],
    ['−43', '2（1−2+44）', '4P = (2,3)', '4', '—', 'ramified'],
], widths=[1.4, 5.4, 4.0, 1.8, 1.6, 2.4], aligns=[C, C, C, C, C, C], font=8.5)

para('y 值假说在这里死得干干净净：同一个 y = 3，−8 给 1 倍、−19 给 2 倍；'
     '同一个 y = 2，−7 给 1 倍、−43 给 4 倍。'
     '表示所需的 y 与倍数之间没有函数关系。')

para('−43 这一行要单独说：N | D，43 在 Q(√−43) 中是 ramified 而不是 split，'
     'GZ 定理的互素前提不成立，所以它的倍数 4 不能拿来和 w/2 比较。'
     '但 ψ 仍然干净地落在 4P 上（误差 10^-57），这个 4 = 2^2 与 −19 的 2 = 2^1 都是 2 的幂，'
     '可能指向 bad/ramified 情形下的一套独立机制，本轮没有工具去验证。')

para('结论：43a1 这条测量线到头了。h = 1 的可测点只有四个，四个里一个反例；'
     'h > 1 的点结构上不适用单点检验；D = −43 被 ramified 卡住。'
     '要继续，只能回到 Gross–Zagier 原文对 P_Δ 重数的约定——'
     '那是文献问题，不是计算问题。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)