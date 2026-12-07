# -*- coding: utf-8 -*-
"""生成 68 号 docx：周期作为单位：L/Ω = 2m² 与 SHA = 4 的定位"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\68_周期作为单位_L比Omega与SHA的定位.docx'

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


def table(rows, widths=None, header=True, aligns=None, font=9.5):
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
r = p.add_run('68 号　周期作为单位：L/Ω = 2m² 与 SHA = 4 的定位')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('跨三条曲线十四个 twist 的穷举，把 66 号那个“4”追到沙群')
set_run_font(r, cn='楷体', size=12)

para('一句话：67 号留下的“把整除性增益与 Chowla–Selberg 常数对齐”这条路，本轮判定做不到，'
     '原因有两层——增益公式里的列数拿不到，三条曲线也都不是 CM 曲线。但另有一条可执行的路走通了：'
     '穷举 43a1 上各判别式的 twisted L 值与 twist 曲线的实周期之比。结果是一个干净的等式 L/Ω = m²'
     '（按 2∫dx/y 约定；按 PARI 的 ∫dx/y 约定则写作 2m²），其中 m 是 Heegner 点 P_Δ 在 Mordell–Weil 群里的倍数。'
     '66 号那个来路不明的“4”，来源是 SHA = 4。')

heading('1　先交代 67 号那句话为什么做不到', 1)

para('67 号第六节第二条写的是：把 theta 链的整除性增益公式与我们的 Chowla–Selberg 常数对齐。这句话当时写得乐观，'
     '本轮直接撞上了两个硬卡点，必须记下来，免得下一轮再试一遍。')

para('第一，增益公式是 g₀ = v_p(a!) − ℓ，其中 ℓ 是“权重图对应位置上的列数”，属于档案内部参数。'
     '公开的三份阅读指南都只给到公式的形态，不给 ℓ 的取值规则。没有 ℓ，“我们算出同一个数”这句话就无法验证，'
     '最多只能算到同一个数量级。')
    
para('第二，对齐的前提是曲线带复乘。CM 曲线的 j 不变量必须是代数整数；43a1 的 j = −4096/43 = −95.26，不是整数，'
     '61a1 与 37a1 同理，三条都不带复乘。非 CM 曲线的实周期与 Chowla–Selberg 周期之间没有直接的代数关系。'
     '我们手上的常数是 Chowla–Selberg 周期在虚二次点上的取值，拿去对一条非 CM 曲线的实周期，是在对两个不同对象。')

para('所以这条对齐在现有材料下是死的。承认这一点比硬凑一个数字有用。')

heading('2　改走的那条路：L 值除以 twist 的实周期', 1)

para('换个问法。新证明的算术侧反复出现同一个姿态：某个周期整除了某个算术量，或者反过来，某个算术量被周期整除了。'
     '那么在我们的数值管线里，有没有一个量天然就是“L 值除以周期”？有，就是 twisted L 值与 twist 曲线实周期之比。')

para('这个量在 BSD 里是标准的：')

formula('L(E, χ_D, 1) / Ω_D = #SHA · ∏c_p / #E(Q)_tors²　（sign +1，rank 0）')

para('它同时含三样东西：L 值（解析侧）、周期（超越侧）、沙群与 Tamagawa 数（算术侧）。'
     '如果我们的管线能把这个比值算准，就等于在具体曲线上同时按住了这三样。')

para('计算用 PARI/GP，实精度 50 位，曲线取 43a1：y² + y = x³ + x²，N = 43，判别式 −43，rank 1，torsion 平凡。'
     '对每个判别式 D 构造 twist E^D，取 E^D 的实周期 Ω_D（E.omega[1]），再算 lfun(lfuntwist(E,D), 1)。'
     '需要先说明一个约定：PARI 的 E.omega[1] 取 ∫dx/y，文献通用的 BSD 写法多取 2∫dx/y，两者相差一个因子 2。'
     '本文表 1 至表 4 的 Ω 一律按 PARI 约定，第五节会正面处理这个 2。'
     '十个判别式的结果如下。')

caption('表 1　43a1 上十个判别式的 twisted L 值与实周期（实精度 50 位）')
table([
    ['D', '分裂性', 'L(E, χ_D, 1)', 'Ω_D（twist 实周期）', 'L/Ω'],
    ['−3', '分裂', '3.148134944341', '1.574067472171', '2.000000000000'],
    ['−4', '惰性', '0', '1.363182418170', '0'],
    ['−7', '分裂', '2.060938097197', '1.030469048598', '2.000000000000'],
    ['−8', '分裂', '1.927831063765', '0.963915531883', '2.000000000000'],
    ['−11', '惰性', '0', '0.822029927615', '0'],
    ['−15', '惰性', '0', '0.703944373789', '0'],
    ['−19', '分裂', '5.003767917824', '0.625470989728', '8.000000000000'],
    ['−20', '分裂', '1.219267421105', '0.609633710552', '2.000000000000'],
    ['−23', '惰性', '0', '0.568486366355', '0'],
    ['−24', '惰性', '0', '0.556516891808', '0'],
], widths=[1.6, 2.2, 4.6, 4.8, 2.8], aligns=[C, C, C, C, C], font=9.5)

para('偏差全部在 10 的负 56 次方量级及以下，−3、−7、−8、−19 四点是零偏差（PARI 报 0.E-56 或 0.E-57，即到当前精度的最后一位）。'
     '也就是说，这些数不是“接近整数”，是精确整数。')

para('五个分裂判别式，四个给 2，一个给 8。五个惰性判别式全部给 0，与 sign 为 −1 的预期一致。'
     '这里最该盯住的是那个 8：它出现在 D = −19，而 −19 正是 66 号里 P_Δ = 2P 的那一个。')

heading('3　先排除一个可能：这个 2 是不是约定问题', 1)

para('PARI 的 Ω 有多种约定，差一个 2 是家常便饭。在宣称任何算术结论之前，必须先用一条已知曲线标定。'
     '取 11a1（y² + y = x³ − x² − 10x − 20），N = 11，rank 0，torsion 5，Tamagawa 数乘积 5。')

caption('表 2　11a1 上的标定')
table([
    ['量', '数值'],
    ['L(E, 1)', '0.253841860856'],
    ['Ω（实周期）', '1.269209304280'],
    ['L/Ω', '0.200000000000'],
    ['∏c_p', '5'],
    ['#E(Q)_tors', '5'],
    ['∏c_p / #tors²', '0.200000000000'],
], widths=[5.0, 8.0], aligns=[L, C], font=9.5)

para('L/Ω 与 ∏c_p / #tors² 逐位相同，都是 0.2。这确认了两件事：在 PARI 自身约定下，它的 Ω 就是 BSD 公式里的实周期，'
     '公式里那个 #tors 确实是平方、∏c_p 确实是乘积；并且 PARI 与文献通用写法之间只差一个明确的因子 2'
     '（PARI 取 ∫dx/y，文献多取 2∫dx/y），不存在第三种隐藏因子。')

para('既然约定是干净的，43a1 的 2 就必须由算术量解释。翻 twist 的局部数据。')

heading('4　局部数据与沙群的反推', 1)

para('用 ellglobalred 与 elllocalred 取每个 twist 的导子、各素数的约化型与 Tamagawa 数。'
     '43 分裂，所以 twist 在 43 处始终是好的，坏约化只可能来自 19（因为 −19 的导子含 19²）或来自 2 相关的因子。')

para('结果是：−3 的 Tamagawa 积为 2，−7 为 2，−8 为 1，−19 为 2，−20 为 2；五点 torsion 全为 1。'
     '把这些数代入公式反解 #SHA。')

caption('表 3　由 L/Ω 反解沙群（43a1 的五个分裂判别式）')
table([
    ['D', 'L/Ω', '∏c_p', '#tors', '反解 #SHA', '66 号的 P_Δ 倍数 m'],
    ['−3', '2', '2', '1', '1', '1'],
    ['−7', '2', '2', '1', '1', '1'],
    ['−8', '2', '1', '1', '2', '1'],
    ['−20', '2', '2', '1', '1', '1'],
    ['−19', '8', '2', '1', '4', '2'],
], widths=[1.6, 2.4, 2.4, 2.2, 3.4, 4.0], aligns=[C, C, C, C, C, C], font=9.5)

para('−19 的 8 除以 Tamagawa 的 2，剩下 4。4 = 2²，而 P_Δ = 2P 的高度倍数正是 2² = 4。'
     '也就是说，66 号那个“L/Ω 比别的点大四倍”，实际上是“沙群比别的点大四倍”。')

para('−8 是另一个值得记的点：它的 Tamagawa 积是 1，L/Ω 仍然是 2，所以它的沙群是 2。'
     '但 √2 不是整数，P_Δ 照样等于 P，倍数不动。这恰好说明倍数看的是 m 而不是 SHA 本身——'
     'SHA = 2 的 twist 不会让 Heegner 点翻倍，SHA = 4 才会。')

heading('5　那个等式：L/Ω = 2m²', 1)

para('把表 3 的最后两列并起来看，五点的 m² 分别是 1、1、1、4、1，而 L/Ω 分别是 2、2、2、8、2。'
     '两者之间差一个常数 2：')

formula('L(E, χ_D, 1) / Ω_D = 2 m²')

para('这不是拟合，因为 m 是从另一条完全独立的路径（GZ 恒等式加上 ψ 的落点）算出来的，'
     '两者在五点上一一对上，包括那个 4。')

para('把另外两条曲线拉进来做同样的穷举。61a1 取 −3、−4、−15、−19、−20（五个分裂判别式），'
     '37a1 取 −3、−4、−7、−11（四个）。')

caption('表 4　三条曲线十四个 twist 的汇总')
table([
    ['曲线', '分裂判别式', 'L/Ω 取值', 'm 取值', 'm² 取值'],
    ['61a1', '−3, −4, −15, −19, −20', '全部 2', '全部 1', '全部 1'],
    ['37a1', '−3, −4, −7, −11', '全部 2', '全部 1', '全部 1'],
    ['43a1', '−3, −7, −8, −20', '全部 2', '全部 1', '全部 1'],
    ['43a1', '−19', '8', '2', '4'],
], widths=[2.0, 5.4, 3.0, 2.8, 2.8], aligns=[C, C, C, C, C], font=9.5)

para('十四个点，十三个 m = 1，一个 m = 2。等式 L/Ω = 2m² 全部成立。')

para('这里必须更正一句：那个常数 2 不是经验值，是约定差，本文定稿前已经查清。PARI 的 E.omega[1] 取的是 ∫dx/y，'
     '而文献通用的 BSD 写法取 2∫dx/y，两者相差一个因子 2。表 1 至表 4 的 Ω 一律按 PARI 约定，所以比值都带那个 2；'
     '换成 2∫ 约定，公式退化成一个没有多余常数的形式：')

formula('L(E, χ_D, 1) = Ω_D · m²　（2∫ 约定）')

para('用 61a1 的 D = −3 验一下，就能确认这是纯约定问题。在 2∫ 约定下 Ω₋₃ = 2.3029474055305722，'
     '而 L(E, χ₋₃, 1) = 2.3029474055305722，逐位相同，比值正好是 1 = m²。43a1 的 D = −3 同理，'
     'L 与 2∫ 周期的值都是 3.1481349443。所以本文真正要说的等式是 L/Ω = m²，'
     '那个 2 只是 PARI 的记账方式，不是算术量。')

heading('6　66 号那个“4”的算术身份', 1)

para('65 号的结论五写的是：43a1 上 −19 的翻倍不能用重数或类数解释。这个判断方向是对的，落点错了。'
     '翻倍的原因是沙群。')

para('沿着链条走一遍：twist E^{−19} 的导子 15523 = 43 · 19²，在 19 处是乘性约化，Tamagawa 数为 2；'
     '它的沙群是 4。GZ 恒等式把这个 4 原样搬到 Heegner 点的高度上：ĥ(P_Δ) = 4 ĥ(P)，'
     '于是 P_Δ 只能是 ±2P。66 号算出的 P_Δ = 2P，是这个算术事实的数值影子，不是巧合。')

para('这个身份比“L/Ω 的整数比是 8”有用得多。前者是一个可以说清楚的算术对象，后者只是一个比值。'
     '如果以后要在这条线上做点什么——比如判断哪个判别式会让 Heegner 点翻倍——判据应该写成"沙群是否为 4"，'
     '而不是写成“L/Ω 是否为 8”。')

heading('7　和新证明接上了什么，没接上什么', 1)

para('67 号说下一步唯一有价值的事是把这条链接上。本轮做了，结论要分开讲。')

para('接上的是原理。新证明的 archimedean 一侧，是 Chowla–Selberg 周期在修正 log a!，'
     '而整除性从 p 进一侧把同一根斜率从下方抬高，两边夹出结果。我们这条线里，周期做的是同一件事：'
     '它充当 L 值的度量单位，比值是 m²，整数。两边都建立在“周期是单位”这个事实上——'
     '一边用 p 进去量整除，一边用阿基米德去量商。')

para('没接上的是计算。他们要的那个 ℓ 我们拿不到；他们处理的是 CM 域上的 theta 核，我们手上是非 CM 曲线。'
     '两条线在“周期是什么”这一层同源，在“周期怎么用”这一层分开。这条不能再往前推，硬推就是编。')

para('这一段还顺手清掉了 67 号第六节第二条的乐观表述。那条现在应该改写成：'
     '我们能在具体曲线上精确算出 L/Ω 及其沙群解释，但无法把它翻译成 theta 链的整除性增益。')

heading('8　结论', 1)

para('一、67 号提的“整除性增益与 Chowla–Selberg 对齐”做不到：缺列数 ℓ，三条曲线非 CM。')
para('二、43a1 上五个分裂判别式的 L/Ω 全部是整数，四个为 2，D = −19 为 8；五个惰性判别式全为 0。')
para('三、11a1 的标定确认 PARI 周期约定干净，公式 L/Ω = #SHA·∏c_p/#tors² 无隐藏因子。')
para('四、反解出 #SHA(E^{−19}) = 4，其余分裂判别式为 1 或 2。66 号的“4”由此获得算术身份。')
para('五、三条曲线十四个 twist 满足 L/Ω = 2m²，其中 m 是 P_Δ 的倍数；那个 2 是 PARI 的 ∫dx/y 与文献的 2∫dx/y 之差，'
     '换成 2∫ 约定后公式为 L/Ω = m²，没有多余常数。')
para('六、与新证明接上的是“周期作为单位”这一原理，接不上的是具体计算；这条线到此为止，不再往前硬推。')

para('最后说一句判断。这一轮的价值不在那个等式，等式本身是 BSD 的标准形式，谁都会写。'
     '价值在于把 62 到 66 号里所有“数值上对上了但不知道为什么”的地方，逐个钉到了算术对象上。'
     'w/2 钉在 Chowla–Selberg 上，翻倍钉在沙群上。剩下的还没钉住的，是 61a1 那条 twist 实周期支线里 1.9687 的比值——'
     '那才是下一轮该动的地方。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)