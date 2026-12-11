# -*- coding: utf-8 -*-
"""生成 78 号 docx：复点怎么读——次数、y∈Q(x)、强制次数判据"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\78_复点怎么读_次数等于类数.docx'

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
r = p.add_run('78 号　复点怎么读：次数等于类数')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('43a1 上 25 个判别式的次数结构、y ∈ Q(x)，以及 algdep 该看哪个数')
set_run_font(r, cn='楷体', size=12)

para('一句话：虚二次判别式对应的模符号点是一个代数点，读它的正确做法是先定域次数、再求极小多项式、最后把整条 Galois 轨道求和。三件事里最容易错的是第一件——次数猜小了一档，后面每一步都还在跑，还会返回“残差 10⁻¹⁰⁰”的漂亮结果，但那是伪关系。这一号的用处就是把这条链子上的判据钉死。')

heading('1　问题的形状', 1)

para('要读的量是这样构造的：取 CM 点 τ = (−b + i√|Δ|)/(2N)，算裸和 S = Σ (a_n/n)qⁿ，再作 P_Δ = ellztopoint(E, S)。单点的坐标是超越数，读不出来；能读的是整条 Galois 轨道的和，它落在 E(Q) 上，等于 mP，m 是正整数。')

para('所以“读点”实际是三步：定 x 的极小多项式，由它给出全部共轭点，再把这些点相加。第一步定的是次数，第二步定的是 y 怎么随 x 走，第三步才是群律。任何一步选错，结果都不会报错，只会给一个看起来合理的数。')

para('此前的困境是 −132 读得出、−104 读不出，当时归因于“域次数太大”。这个诊断是错的。−104 的类数只有 6，−132 的是 4，两者并不在一个量级上对立；真正的问题是当时一律按次数 4 去拟合，对 h = 6 的判别式，四次拟合必然落到伪关系上。')

heading('2　次数结构：deg x 等于类数', 1)

para('把已判定的判别式按类数归堆，x 的极小多项式次数整齐地等于类数，一个不差。')

caption('表 1　43a1 上 h > 1 的 20 个判别式的 x 次数')
table([
    ['h', '判别式', 'deg x', '个数'],
    ['2', '−20　−51　−88　−91　−115　−123　−148', '2', '7'],
    ['4', '−39　−55　−132　−136　−155　−168　−184', '4', '7'],
    ['5', '−179', '5', '1'],
    ['6', '−104　−116', '6', '2'],
    ['7', '−151', '7', '1'],
    ['10', '−119　−159', '10', '2'],
], widths=[1.6, 9.4, 2.4, 2.0], aligns=[C, L, C, C], font=9.0)

para('另外 5 个 h = 1 的（−3、−7、−8、−19、−163）给有理点，次数 1。合起来 25 个判别式，deg x = h(Δ)，零例外。')

para('这条为什么应该成立，道理不深：模符号点落在 H 上（D 基本、N 在 K 里完全分裂时，H 是 K 的 Hilbert 类域，[H : K] = h），而 x 是 H 里的一个元素，所以 [Q(x) : Q] ≤ 2h 是先验的界。实测只有 h，正好是界的一半，说明 Q(x) 是 H 的指数 2 子域，x 是它的本原元。')

para('这里有一句必须先说清楚，免得读成更强的意思：x 不是 H 的本原元。[H : Q] = 2h，而 deg x 只有 h，两者差一倍。又因为 x 是复数（−55 给 0.411 + 2.114i），Q(x) 不等于极大实子域 H⁺——H⁺ 是实的，装不下它。所以固定 Q(x) 的那个二阶自同构不是复共轭，而是复共轭乘上一个 Atkin–Lehner 型对合。具体是哪一个对合，目前没定；这是可查的量，查法是把 Q(x) 与 H 的各个二阶固定域逐个比对。')

para('这一条是经验事实，25 个样本全中，不是定理。反过来，若某天真出现 deg x < h，那说明这个点掉进了更小的子域，那本身有信息量，值得单独查，而不是当噪声丢掉。')

para('所以“域次数”从来不是障碍。h = 10 也只是十次多项式，400 位精度足以把它定出来。之前以为次数大，是因为把 h = 6 和 h = 10 的判别式都塞进了次数 4 的框架。')

heading('3　y 落在 Q(x) 里', 1)

para('定了 x，第二步是 y。这里有一个很省事的结构：y 是 x 的多项式，次数小于 h，系数是整数。用 lindep([1, x, …, x^{h−1}, y]) 直接给出这个关系：')

formula('Σ_{j=1}^{h} rel_j·x^{j−1} + rel_{h+1}·y = 0，　即 y = −(1/rel_{h+1})·Σ_{j=1}^{h} rel_j·x^{j−1}')

para('于是给定任一共轭 x^σ，y^σ 由同一个多项式唯一算出，不必在 2^h 个符号分支里挑。这是把“枚举”换成“代入”，省掉的分支数是 2^h 量级。')

caption('表 2　九个复点的 y 关系与代回残差')
table([
    ['Δ', 'h', 'rel（lindep 给出）', 'max |rel|', '代回残差'],
    ['−55', '4', '[2, −1, 2, −1, 3]', '3', '0'],
    ['−155', '4', '[5, −5, −1, 1, −16]', '16', '1.0e−402'],
    ['−184', '4', '[9, 12, 7, 1, 1]', '12', '9.5e−402'],
    ['−179', '5', '[7, 8, 8, −3, 1, 11]', '11', '2.3e−402'],
    ['−104', '6', '[−7, −26, −8, 7, −1, −2, −19]', '26', '3.8e−403'],
    ['−116', '6', '[2, 1, 2, 14, 4, 1, 4]', '14', '1.1e−401'],
    ['−151', '7', '[−9, 474, 199, −28, 59, −7, 1, 369]', '474', '1.2e−402'],
    ['−119', '10', '（11 个系数，从略）', '98588', '8.8e−399'],
    ['−159', '10', '（11 个系数，从略）', '4289338', '1.4e−399'],
], widths=[1.6, 1.2, 6.6, 2.2, 3.0], aligns=[C, C, L, C, C], font=8.5)

para('残差一列是把每个共轭点代回 y² + y = x³ + x² 得到的最大偏差。它是最重要的一列：迹落在有理点这件事本身还可能是巧合，但十个共轭点同时在曲线方程上差 10⁻³⁹⁹，不可能是巧合。关系是真的。')

para('要注意 rel 的系数会随 h 涨，−159 已经到 4×10⁶。这并不说明关系不可信，只说明 x 在 h = 10 时不是好生成元——y 要用十次多项式才写得出来，中间系数自然变大。若嫌它难看，可以对极小多项式做 polredbest 换一个本原元，系数会降下来；但判定不需要这一步。')

para('两个“高度”必须分开记：极小多项式本身的系数高度 H 很小（10 到 80），这是它可信的理由；rel 的最大系数大，那是表示的问题，不是真伪的问题。表 A2 在 77 号里，两者并列，就是为防这个混淆。')

heading('4　强制次数：判据是高度不是残差', 1)

para('这是这一号最该留下的一条。同一个 x，用次数 4 和用次数 h 各拟合一次，结果对比如下。')

caption('表 3　同一 x 在两个次数下的系数高度')
table([
    ['Δ', 'h', 'H（次数 4）', 'H（次数 h）', '相差'],
    ['−55', '4', '5', '5', '同'],
    ['−155', '4', '50', '50', '同'],
    ['−184', '4', '66', '66', '同'],
    ['−179', '5', '≈10¹³⁰', '57', '10¹²⁸'],
    ['−104', '6', '≈10¹³⁰', '10', '10¹²⁹'],
    ['−116', '6', '≈10¹³⁰', '15', '10¹²⁸'],
    ['−151', '7', '≈10¹³⁰', '63', '10¹²⁸'],
    ['−119', '10', '≈10¹³¹', '22', '10¹²⁹'],
    ['−159', '10', '≈10¹³⁰', '80', '10¹²⁷'],
], widths=[1.8, 1.4, 4.2, 4.2, 4.0], aligns=[C, C, C, C, C], font=9.0)

para('h = 4 的三行两边相同，因为次数本来就该是 4。h ≥ 5 的六行差到 10¹²⁷ 以上：次数 4 的拟合给出的多项式系数是 130 位整数，这种量级的“关系”没有任何算术意义，它只是 400 位精度下 LLL 在五维格里的最短向量。')

para('而且它会跟着精度走。同一批判别式在 200 位精度下拟合，伪关系的系数是 10⁶⁰ 到 10⁹⁰；提到 400 位，就变成 10¹³⁰。真正的极小多项式高度不动：−155 一直是 50，−184 一直是 66，−119 一直是 22。')

para('所以判据不是残差。algdep 的返回值是“在给定精度下残差小于阈值”的关系，精度越高，它越容易用大系数伪造一个。该看的是高度：H 在 10 到 10² 量级才接受，H 到了 10⁶ 以上就该怀疑次数选错。这条规则比任何残差阈值都硬，因为它不随精度漂。')

para('附带一条：algdep 返回的是 t_POL，取系数要用 polcoeff，不能用 [i] 下标；求高度也不要在 gp 里写 polcoeff(p, 0..h) 这种区间，语法不过，要写足循环。这类细节不影响数学，但会让你误以为脚本跑了——本轮就有一份脚本因为这行语法整份被跳过，输出只有一行 done。')

heading('5　部分迹为什么失败', 1)

para('在想到“整条轨道求和”之前，试过的办法是先取部分迹：s = x + x̄，N = |x|²，把二元组 (s, N) 当作不变量去拟合。这在 deg x = 2 时完全正确，因为此时复共轭就是唯一的非平凡 Galois 元素，s 和 N 都在 Q 上。')

para('但 deg x ≥ 4 时复共轭只是 Gal(H/Q) 里的一个元素，x + x̄ 落在实子域，一般不是有理数。−55 早期给出的 x = 0.5356873… 就是这个现象：算得挺准，值是实数，但不是有理数。当时把它当成“精度不够”，其实精度从来不是问题——问题在于投影选错了，把一个四次点的复共轭部分迹当成了 Q 上的量。')

para('这条教训可以直接推广成一句判断：读出来的东西如果不是有理数而是实数，先怀疑投影，别怀疑精度。有理性的检验很便宜——连分数或 algdep 一次就能看出它是 √13 这类二次无理还是真的超越近似。')

heading('6　可复用的清单', 1)

para('一、算 h = qfbclassno(Δ)。次数先有，再去拟合，不要反着来。')

para('二、解 b² ≡ Δ (mod 4N)，配 b ≡ Δ (mod 2)，取最小 b，τ = (−b + i√|Δ|)/(2N)。同一判别式的不同 b 分支给出共轭点，任取一个即可。')

para('三、q = e^{2πiτ}，S = Σ_{n≤6000} (a_n/n)qⁿ，裸和不乘 2πi，精度给到 400 位。')

para('四、(x, y) = ellztopoint(E, S)。')

para('五、p = algdep(x, h)，先看高度。H ≤ 10² 接受，H ≥ 10⁶ 说明次数选错，回去改 h 而不是加精度。')

para('六、rel = lindep([1, …, x^{h−1}, y])，然后把这 h 个共轭点逐个代回曲线方程验残差。残差到 10⁻³⁰⁰ 才算关系成立。')

para('七、polroots(p)，逐根用 rel 算 y，用自写群律相加。复合点不能喂 elladd 或 ellheight，会报 not a rational point；43a1 上的群律是 λ 的泛用/倍增两分支，ν = y₁ − λx₁，x₃ = λ² − 1 − x₁ − x₂，y₃ = −(λx₃ + ν) − 1。')

para('八、看迹。它必须落在 ZP 上，误差应该到精度量级（10⁻⁴⁰⁰ 而不是 10⁻¹⁰）。落在 10⁻¹⁰ 说明前面某一步的关系是伪的。')

heading('7　结论', 1)

para('一、deg x = h(Δ)，43a1 上 25 个判别式零例外，含 h = 10 的两个。这个 h 是 [H : K]，而 [Q(x) : Q] = h 说明 Q(x) 是 H 的指数 2 子域，且不是极大实子域。')

para('二、y ∈ Q(x)，且是一个次数小于 h 的整系数多项式，由 lindep 直接给出。这使共轭点的 y 唯一确定，不必枚举符号分支。')

para('三、判据是系数高度，不是残差。伪关系的高度随精度涨（200 位时 10⁶⁰ 到 10⁹⁰，400 位时 10¹³⁰），真关系的高度不动。')

para('四、“域次数太大”这个诊断是错的，代价是九个复点卡了一整轮。实际障碍只是把次数固定成了 4。')

para('五、部分迹只有在 deg x = 2 时可用；deg ≥ 4 时它落在实子域，读出来是实数而不是有理数，这不是精度问题。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))