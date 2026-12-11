# -*- coding: utf-8 -*-
"""生成 79 号 docx：89a1 上次数与倍数同时成立"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\79_89a1_次数与倍数同时成立.docx'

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
r = p.add_run('79 号　89a1：次数与倍数在同一条曲线上同时成立')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('十个判别式，deg x = h 与 m = u·c 各 10/10；u = 2 首次命中')
set_run_font(r, cn='楷体', size=12)

para('一句话：78 号讲的是方法，这一号把方法挪到第二条曲线上。挪过去之后两件事都成立——次数 10/10，倍数 10/10，而且一直没露面的 u = 2 在这一组里被抓住了。')

heading('1　为什么必须换曲线', 1)

para('43a1 上 25 行全对上，仍然留下一个说不清的疑点：整套归一化会不会与 43a1 的某个特殊性绑在一起？N = 43 这个数、Ω 的具体值、−3 可用作参照——任何一处特殊，都可能让那 25 行成为一个自洽的封闭系统，而不是对一般情形的证据。')

para('排除它的办法只有换曲线，而且要在同一张表上同时验两件事。只对一边不够：倍数对而次数不对，说明读点过程有系统偏差，那个“对”不可信；次数对而倍数不对，说明归一化没接上，那个“对”也白搭。两件同时成立，才说明这套东西是可以搬的。')

heading('2　设定与筛选', 1)

para('89a1：y² + xy = x³ − 2x² + 1，N = 89，秩 1，无挠，生成元 P = (1, 0)，根数 w = −1。取负是 (x, y) ↦ (x, −y − x)。')

para('判别式先要过根数关。对负基本判别式 D，需要 (D/89) = +1 才有 b 分支。这一步从 43a1 用的 25 个里筛出 10 个；在这批里，“(D/89) = +1”与“b 分支存在”完全等价，十个都是四条分支。筛掉的 15 个当中，−3、−7、−19、−163 在 K 里惰性，L 值为零，本来也不该给点。')

para('十个判别式是 −4、−8、−11、−20、−39、−55、−88、−136、−168、−179，类数分别为 1、1、1、2、4、4、2、4、4、5。其中 −4 与 −11 不在 43a1 那 25 个里，是这次新加的样本。')

heading('3　次数：10/10', 1)

para('每个判别式都用次数 h 拟合 x 的极小多项式，同时用次数 4 再拟合一次作对照。')

caption('表 1　89a1 上十个判别式的次数与系数高度')
table([
    ['Δ', 'h', 'deg x', 'H（次数 h）', 'H（次数 4）', '迹'],
    ['−4', '1', '1', '—', '—', '2P'],
    ['−8', '1', '1', '—', '—', 'P'],
    ['−11', '1', '1', '—', '—', '−P'],
    ['−20', '2', '2', '1', '2', 'P'],
    ['−39', '4', '4', '1', '1', '−P'],
    ['−55', '4', '4', '3', '3', 'P'],
    ['−88', '2', '2', '2', '2', '2P'],
    ['−136', '4', '4', '10', '10', '−P'],
    ['−168', '4', '4', '14', '14', '4P'],
    ['−179', '5', '5', '8', '≈10¹³⁰', '−2P'],
], widths=[1.8, 1.4, 1.8, 3.2, 3.6, 2.4], aligns=[C, C, C, C, C, C], font=9.0)

para('硬样本是四个 h = 4 和一个 h = 5，五个全中；三个 h = 1 平凡，两个 h = 2 也接近平凡，但至少排除了“次数被高估”这一侧。')

para('H（次数 4）这一列只有 −179 爆掉，给 10¹³⁰；−88 与 −20 的 h = 2，按 4 次拟合照样给 2，因为 LLL 返回的是那条二次式乘上别的东西，高度仍是小量级。这就是 78 号那句话的实证：次数给大了只返回可约式，给小了才造假关系。')

heading('4　多项式与 y 的关系', 1)

para('七个 h > 1 的极小多项式如下。系数高度 1 到 14，比 43a1 那批更小（那边最高到 80）；rel 的最大系数 3 到 7，没有一个超过 10，说明 x 在 89a1 上是好生成元，不像 43a1 的 −159 要绕到 10⁶。')

caption('表 2　89a1 上七个 h > 1 的极小多项式与 y 关系')
table([
    ['Δ', 'h', '极小多项式', 'rel', '残差'],
    ['−20', '2', 'x² − x − 1', '[0, −1, −1]', '0'],
    ['−88', '2', 'x² − 2x − 1', '[−1, 0, 1]', '4.2e−404'],
    ['−39', '4', 'x⁴ − x³ − x² + x + 1', '[1, 0, −1, 1, 1]', '1.2e−404'],
    ['−55', '4', 'x⁴ − 3x³ + 3x² − 3x + 1', '[1, −1, 3, −1, 1]', '2.3e−404'],
    ['−136', '4', 'x⁴ − 5x³ + 10x² − 3x − 1', '[−1, 7, −6, 1, −3]', '9.3e−404'],
    ['−168', '4', 'x⁴ − 4x³ + 11x² − 14x + 7', '[−5, 6, −4, 1, −2]', '8.3e−404'],
    ['−179', '5', 'x⁵ − 2x⁴ − 3x³ + 4x² + 7x − 8', '[−2, 1, 1, −1, 0, −2]', '3.8e−404'],
], widths=[1.6, 1.2, 7.4, 4.2, 2.4], aligns=[C, C, L, C, C], font=8.5)

para('残差一列是把每个共轭点代回 y² + xy = x³ − 2x² + 1 得到的最大偏差，量级 10⁻⁴⁰⁴，与 400 位精度的水平一致。')

para('同一个 −179 可以横着比一下：在 43a1 上它给 x⁵ − 7x⁴ + 31x³ − 57x² + 52x − 28（H = 57），在 89a1 上给 x⁵ − 2x⁴ − 3x³ + 4x² + 7x − 8（H = 8）。多项式完全不同，次数一模一样。所以次数是域的量，不是曲线的量。')

heading('5　倍数：m = u·c，10/10', 1)

para('解析侧的 c 由 L 值的比值给出，几何侧的 m 是上一节那个迹。两者的关系由 u 接通。')

caption('表 3　89a1 上十个判别式的解析 c 与几何 m')
table([
    ['Δ', 'h', 'L(E, χ_Δ, 1)', 'r / r(−8)', 'c', 'u', 'm', 'm / c'],
    ['−4', '1', '2.2993520442', '1', '1', '2', '2', '2'],
    ['−8', '1', '1.6258874228', '1', '1', '1', '1', '1'],
    ['−11', '1', '1.3865614530', '1', '1', '1', '1', '1'],
    ['−20', '2', '1.0283014950', '1', '1', '1', '1', '1'],
    ['−39', '4', '0.7363819956', '1', '1', '1', '1', '1'],
    ['−55', '4', '0.6200891328', '1', '1', '1', '1', '1'],
    ['−88', '2', '1.9608940119', '4', '2', '1', '2', '1'],
    ['−136', '4', '0.3943356223', '1', '1', '1', '1', '1'],
    ['−168', '4', '5.6767635706', '16', '4', '1', '4', '1'],
    ['−179', '5', '1.3748931267', '4', '2', '1', '2', '1'],
], widths=[1.7, 1.3, 3.8, 2.4, 1.3, 1.3, 1.3, 1.9],
   aligns=[C, C, C, C, C, C, C, C], font=9.0)

para('这里 r = √|Δ|·L(E, χ_Δ, 1)，c 是 r/r(−8) 开方。表里 m/c 一列除了 −4 全是 1，而 −4 的 2 正是 u。')

heading('6　u = 2 第一次命中', 1)

para('D = −4 时 K = Q(i)，O_K^* = {±1, ±i}，模去 ±1 得 u = 2。几何给 2P，解析给 c = 1，商正好是 2。')

para('这是 u 的第二个取值第一次被实证。此前 u 只在 D = −3 上见过 3（43a1 给 3P，61a1 给 3P′），其余全是 1。现在三个可能取值 {3, 2, 1} 都出现了，都对上。')

para('这一条的价值比再加十行 c = 1 高得多。c = 1 只是默认值，测它等于没测；u = 2 测的是单位群那一端的机制，而它只在 D = −4 这一个判别式上出现，全样本里只此一处。')

heading('7　归一化怎么定住的', 1)

para('43a1 靠 c(−3) = 1 定常数 K = √3·L(−3) = 5.45270。89a1 上 −3 惰性，这个参照不存在，本来是个麻烦。')

para('实际是靠离散性定住的：十个比值是 1、1、1、1、1、1、4、1、16、4，最小公因数是 1。若真实的 c 是这些数乘一个公共常数 α，而 c 必须是正整数，因为七个比值恰好等于 1，α 只能取 1。所以这张表的 c 不是“凑整数”凑出来的，方向相反——是整性与重合把尺度锁死了。')

para('这个办法有前提：样本里必须出现至少一个 c = 1。若一条曲线上所有 c 都大于 1，这条路走不通，得另找参照判别式。这一点写在这里，是为了下次不要默认它总能成。')

heading('8　两种算法互校', 1)

para('c 依赖 L(E, χ_Δ, 1)，这个值用了两条互相独立的路线。')

para('一条是 PARI 的 lfuntwist，走的是函数方程的近似泛函方程；另一条是 75 号一直在用的平滑模和，即 2·Σ χ_Δ(n)·a_n/n·e^{−2πn/(√N|Δ|)}，取两万项。对 D = −8，两者分别给 1.62588742278538388902058 与 1.625887422785383889，相对差 3.6×10⁻²²，正是两万项截断该有的水平。')

para('这两条不是同一个公式跑两遍：一条从 L 函数的函数方程来，一条从模形式的 Mellin 平滑和来，中途只共享 a_n。它们一致，才说明这一组 c 与 75 号那批在同一个口径上，可以直接并列。')

heading('9　与 43a1 的逐行对照', 1)

para('十个判别式里有七个在 43a1 上也判定过，可以直接对照。')

caption('表 4　同一判别式在两条曲线上的 c')
table([
    ['Δ', '43a1 的 c', '89a1 的 c', '是否相同'],
    ['−20', '1', '1', '同'],
    ['−39', '1', '1', '同'],
    ['−55', '1', '1', '同'],
    ['−88', '3', '2', '不同'],
    ['−136', '1', '1', '同'],
    ['−168', '2', '4', '不同'],
    ['−179', '1', '2', '不同'],
], widths=[2.2, 4.0, 4.0, 3.4], aligns=[C, C, C, C], font=9.0)

para('四个相同、三个不同。不同的三个是 −88（3 对 2）、−168（2 对 4）、−179（1 对 2）。同一判别式、同一个 L 函数族、两条曲线，倍数差到一倍甚至两倍。')

para('至此 c_Δ = c(E, Δ) 是二元函数这件事，不再是从一处偏差推出来的猜测，而是三条曲线上的直接计数：43a1 与 61a1 上 −19 是 2 对 1、−88 是 3 对 1；43a1 与 89a1 上又有这三行。要维持“c 只由 Δ 决定”的说法，得把这些差全部解释成归一化错误，而两条路线互校到 10⁻²² 已经把这条路堵死。')

heading('10　仍然空着的', 1)

para('一、u = 3 在这条曲线上取不到：−3 惰性。所以 89a1 只贡献了 u = 2 与 u = 1，u = 3 仍然只有 43a1 与 61a1 两条曲线的证据。')

para('二、秩 0 的曲线从未测过。所有样本都是秩 1、w = −1、无挠点，这是构造的前提，不是选择。')

para('三、筛选带有偏。(D/89) = +1 这个条件把判别式切成两半，样本天然偏向其中一半；若有某个算术性质与 Kronecker 符号相关，这张表看不出来。')

para('四、h > 10 未测。这一号最高到 5，43a1 那批最高到 10，再往上没碰过。')

para('五、这一号只做了 89a1 一条新曲线。第三条真正独立的标尺（83a1 只有 −8 一行）还没铺开。')

heading('11　结论', 1)

para('一、deg x = h(Δ)，89a1 上 10/10。加上 43a1 的 20 个 h > 1，两个曲线上 27 个样本零例外。')

para('二、m = u·c，89a1 上 10/10。这是第三条曲线上的完整一组（43a1 25 行、89a1 10 行，61a1 与 83a1 零散几行）。')

para('三、u = 2 首次实证。D = −4 给 2P 与 c = 1，商为 2。{3, 2, 1} 三个取值全部出现、全部对上。')

para('四、c 随曲线变，新增三个反例。−88、−168、−179 在两条曲线上差一倍。')

para('五、两条独立算法互校到 3.6×10⁻²²，这一组 c 与 75 号同口径。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))