# -*- coding: utf-8 -*-
"""生成 80 号 docx：89a1 的 86 个判别式、c 的全谱、Sha 列"""
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

RES = r'C:\proj2\_rh14_zeroside\_tab80.res'
OUT = r'C:\proj2\_rh14_zeroside\80_89a1的86个判别式_c的全谱与Sha.docx'

rows = []
for ln in open(RES, encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if not ln.startswith('-'):
        continue
    f = ln.split('|')
    if len(f) != 9:
        continue
    rows.append(dict(d=int(f[0]), h=int(f[1]), c=int(f[2]), k=int(f[3]),
                     tam=int(f[5]), sha=int(f[6]), s2=int(f[7]), note=f[8]))

rows.sort(key=lambda r: (r['h'], -r['d']))          # h 升序，Δ 绝对值降序
ok = [r for r in rows if r['note'] == 'OK']
zero = [r for r in rows if r['note'] == 'L0']
assert len(rows) == 86 and len(ok) == 75 and len(zero) == 11, (len(rows), len(ok), len(zero))

# 统计
from collections import Counter
cd = Counter(r['c'] for r in ok)
c43 = {1: 16, 2: 2, 3: 4, 4: 1, 5: 1, 7: 1}
sha_dist = Counter(r['sha'] for r in ok)
tam8 = [r for r in ok if r['tam'] == 8]
bad_tam = [r for r in ok if r['tam'] not in (2, 8)]
assert not bad_tam
# 恒等式 #Sha * tam == 2 c^2
for r in ok:
    assert r['sha'] * r['tam'] == 2 * r['c'] ** 2, r
cmax = max(r['c'] for r in ok)
cmin = min(r['c'] for r in ok)

inter = [(-8, 1, 1), (-20, 1, 1), (-39, 1, 1), (-55, 1, 1), (-88, 3, 2),
         (-123, 5, 1), (-136, 1, 1), (-168, 2, 4), (-179, 1, 2)]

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
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if align is None else align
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
    pf.space_before = Pt(5)
    pf.space_after = Pt(5)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=5, after=3):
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


def table(rows_, widths=None, font=8.5):
    t = doc.add_table(rows=len(rows_), cols=len(rows_[0]))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows_):
        tr = t.rows[i]
        trPr = tr._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if i == 0:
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
            pf.space_before = Pt(0.5)
            pf.space_after = Pt(0.5)
            pf.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(16)
p.alignment = C
r = p.add_run('80 号　89a1 的 86 个判别式：c 的全谱，与 Sha 的完全平方')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = C
r = p.add_run('从 10 行扩到 75 行，两路 75/75 一致；c 不是 Δ 的函数，Sha 被 c 完全决定')
set_run_font(r, cn='楷体', size=12)

para('一句话：79 号的十行太小，看不出 c 的结构。这一号把样本扩到 86 行，顺手把 BSD 那一列补上。结果三条——c 从 %d 到 %d 全谱铺开，2 的幂假设当场死；c 不是 Δ 的函数，九行交集里有四行反向；Sha 全部是完全平方，而且被 c 与 Tamagawa 数逐行钉死，不留一个自由度。' % (cmin, cmax))

heading('1　这一轮要问什么', 1)

para('79 号那十行里 c 最大只到 4，而且 1 占了七个。这样的分布既可能是“c 就该很小”，也可能只是样本太窄，两种解释分不开。要分开只有一个办法：把可选集铺满。')

para('同时要问三个问题。第一，c 有没有界，是不是只在 2 的幂上取值——如果只在 2 的幂上，这套东西就和 2-下降绑在一起，能直接接 Selmer 的结构；如果是全谱，那它就是另一个东西。第二，同一个 Δ 换一条曲线还给同一个 c 吗——如果给，c 就是 Δ 的算术不变量，与曲线无关，那更好办；如果不给，c 至少携带 (E, Δ) 的联合信息。第三，BSD 里那个 Sha，在这套归一化下长什么样。')

para('第三个是顺手的，但它是这一号唯一一个能把“我们的 c”与外部算术不变量对上的接口。如果 Sha 被 c 决定，那么任何“用 Sha 验证 c”的做法都是循环论证——这件事得先钉死，后面才不会白走。')

heading('2　两路算法与它们的独立性', 1)

para('解析路和 79 号完全一样：对每个判别式 Δ 算扭曲线的中心值，比较')

formula('ρ(Δ) = √|Δ| · L(E^Δ, 1) / Ω(E),    ρ = κ · c²,    κ = 0.82820337995129544005329131763518992342')

para('κ 由 79 号用离散性定死，本轮不再动。判据是 ρ/κ 必须是一个整平方，残差在 400 位精度下应为零。')

para('几何路也照旧：模符号和在 τ = (−b + i√|Δ|)/(2N) 上取值得到 P_Δ = (x, y)，用次数 h 拟合 x 的极小多项式，取共轭求和得迹 T，再在 ⟨P⟩ 里识别整数 k。u = 1 时 c = |k|，D = −4 时 u = 2、|k| = 2c，这是唯一需要人工补因子的一行。')

para('两路的输入不重叠：解析路只要 a_n 和 L 值，几何路只要模符号与群律，连 Ω 都不进几何路。一次一致可以是巧合，75 次逐位一致不是。这是整号文档的证据结构。')

para('枚举条件：|Δ| ≤ 3000、Δ 为基本判别式、(Δ/89) = +1、类数 h ≤ 6。前三步给 225 个候选，再过 h ≤ 6 得 86 个。h ≥ 7 的 139 个本轮没跑，边界写在第 8 节。')

heading('3　全表', 1)

para('下表 86 行。k 是几何侧识别的整数，∏c_p 是扭曲线的 Tamagawa 积，Sha 由 L(E^Δ,1)·tors²/(Ω^Δ·∏c_p) 给出，tors 在全部 86 条扭曲线上都是 1。11 个 L = 0 的行没有 Sha，标为“—”。')

def mk(r, show_c=True, show_k=True):
    if r['note'] == 'L0':
        return ['−%d' % -r['d'], str(r['h']), '0', '—', str(r['tam']), '—', '—']
    return ['−%d' % -r['d'], str(r['h']), str(r['c']), str(r['k']),
            str(r['tam']), str(r['sha']), str(r['s2'])]

HDR = ['Δ', 'h', 'c', '几何 k', '∏c_p', '#Sha', 'Sha[2]']

g1 = [r for r in rows if r['h'] <= 4]
g2 = [r for r in rows if r['h'] >= 5]
caption('表 1　89a1 上 h ≤ 4 的 %d 行' % len(g1))
table([HDR] + [mk(r) for r in g1], widths=[3.0, 1.6, 1.8, 2.2, 2.4, 2.6, 2.2])

caption('表 2　89a1 上 h = 5、6 的 %d 行' % len(g2))
table([HDR] + [mk(r) for r in g2], widths=[3.0, 1.6, 1.8, 2.2, 2.4, 2.6, 2.2])

para('几何 k 与 c 的符号不必一致：k 是迹在 ⟨P⟩ 里的指数，带定向，c = |k| 丢的就是这个定向。−4 那一行 k = 2 而 c = 1，因为 u = 2，2 = u·c，这是 79 号已经确立的口径。')

heading('4　c 的分布：2 的幂假设死在这里', 1)

para('75 个非零行的 c 分布如下。43a1 的 25 行并列在旁边，用来对照。')

d_rows = [['c'] + [str(i) for i in range(1, 12)]]
d_rows.append(['89a1'] + [str(cd.get(i, 0)) for i in range(1, 12)])
d_rows.append(['43a1'] + [str(c43.get(i, 0)) for i in range(1, 12)])
caption('表 3　两条曲线的 c 频次（89a1 共 %d 行，43a1 共 25 行）' % len(ok))
table(d_rows, widths=[1.3] + [1.2] * 11, font=8.5)

para('c = 3 出现 %d 次，c = 4 出现 %d 次，c = 5 出现 %d 次，c = 7、9、11 各一次。第一个给出 3 的是 Δ = −67：ρ/κ 与 9 的差在 400 位精度下为零，几何侧同一行给出 k = 3。所以“c 只在 2 的幂上”不是被边缘样本推翻的，是被 %d 个样本同时推翻的。' % (cd[3], cd[4], cd[5], cd[3]))

para('也没有任何单调性可言。c = 1 的行里既有 |Δ| = 4，也有 |Δ| = 2203；c = 11 出现在 |Δ| = 2227。c 与 |Δ|、与 h、与 ∏c_p 都不构成函数关系——它只与 ρ/κ 那个整平方有关，而后者本身没有初等表达。')

para('一条附带的规律倒是干净的：%d 个 ∏c_p = 8 的行（Δ 全为偶数）里，c 一律是偶数。这不是巧合，第 6 节会说明它是 Sha 必须为整数的直接后果。' % len(tam8))

heading('5　同一 Δ 两条曲线：四行反向', 1)

para('43a1 与 89a1 的判别式集合没有完全重叠，交集里 L 值非零的有九行。')

hmap = {r['d']: r['h'] for r in rows}
irows = [['Δ', 'h', 'c（43a1）', 'c（89a1）', '是否相同']]
for d, a, b in inter:
    irows.append(['−%d' % -d, str(hmap[d]), str(a), str(b), '同' if a == b else '异'])
caption('表 4　九行交集')
table(irows, widths=[3.2, 1.6, 3.4, 3.4, 3.0], font=9)

para('五行相同、四行不同。−88 是 3 对 2，连奇偶都翻转；−123 是 5 对 1；−168 是 2 对 4；−179 是 1 对 2。这四行不是数值噪声——两边的残差都在 10⁻¹³⁰⁰ 量级，几何侧也各自给出一致的整数。')

para('结论：c 不是 Δ 的函数。这个否定比“全部对上”更有信息量。它说明 c 携带的是 (E, Δ) 的联合信息，任何写成“c = f(Δ)”的猜测都是错的，包括“c 只依赖 Δ 的类数”“c 只依赖 Δ 的素因子结构”这一类。')

heading('6　Sha 的那一列', 1)

heading('6.1　口径：一个必须先记下的坑', 2)

para('PARI 的 ellglobalred 返回四元组 [N, V, c, fa]：第三个是 Tamagawa 积，第四个是 conductor 的分解。第一版我把第四个当成了 Tamagawa 积，算出来的“Sha”是一堆 0.5、1/3、1/8、60.5——非整数，一眼就知道口径错了。改用第三个分量之后，75 行全部给整数，且全部是完全平方。')

para('这件事值得写进文档：Sha 是不是整数，本身就是口径对不对的判据。非整数不必去解释，直接回去查因子。')

para('Ω 的取法沿用 79 号的结论：扭曲线若有两实分支取 2ω₁，判据是 BSD 自检 Ω·reg = L′(1)；扭曲线全是秩 0，判据退化成“Sha 是否为整数平方”，同样有效。')

heading('6.2　结果', 2)

para('75 行给出的 Sha 只取九个值：1、4、9、16、25、36、49、81、121。没有一行例外，Cassels 判据（Sha 的阶是完全平方）75/75 通过。')

heading('6.3　但它不是独立信息', 2)

para('逐行核对给出')

formula('#Sha · ∏c_p = 2 c²')

para('75 行全部精确成立，没有一行需要四舍五入。把它与 ρ = κc² 对照，可以改写成更本质的形状：')

formula('Ω(E^Δ) · √|Δ| = 2.299352044194928…，对全部 75 个 Δ 恒定')

para('也就是说，扭曲线的周期按 1/√|Δ| 严格缩放，比例常数只与 E 有关，与 Δ 无关。75 行的弥散是 7×10⁻⁷⁷，即 60 位精度下的零。κ 之所以与 Δ 无关，根子在这里；Sha 之所以能被 c 决定，根子也在这里。前面 78 号把 κ 的恒定性当成经验事实记下来，这一号给出了它的来源：它不是关于 L 值的事实，是关于周期的事实。')

para('顺带把 κ 从“拟合常数”升格成“导出量”。由 C = Ω(E^Δ)√|Δ| 与 κ = 2C/Ω(E) 直接算出')

formula('2 × 2.2993520441949282585793821763250587733 / 5.5526265645768008704998067495123865662 = 0.82820337995129544005329131763518992343')

para('与 79 号靠离散性定出的 κ 逐位相同。这一号之后，κ 不再需要归一化步骤，它就是两条曲线的周期之比。')

heading('6.4　于是 Sha 被 c 完全决定', 2)

para('∏c_p = 2 时 Sha = c²；∏c_p = 8 时 Sha = (c/2)²。没有第三种情形，86 行里 ∏c_p 只取这两个值。这也解释了第 4 节末尾那条规律：∏c_p = 8 的行 c 必须是偶数，否则 (c/2)² 不是整数。')

para('Sha[2] 因此只取 1、4、16 三个值。2-部分被 c 的 2-部分精确搬运，没有额外的 2-Selmer 结构漏出来。')

heading('7　三条结论，以及它们对弱 BSD 的用处', 1)

para('第一条：c 是全谱。1 到 %d 都出现，2 的幂假设被 %d 个 c = 3 的样本推翻。' % (cmax, cd[3]))

para('第二条：c 不是 Δ 的函数。九行交集四行反向，含 −88 的奇偶翻转。')

para('第三条：Sha 完全平方，且被 c 与 Tamagawa 数逐行钉死。这一条对弱 BSD 是负面的——在秩 0 的扭曲线上，Sha 不提供关于 c 的任何独立信息，两边是同一条恒等式（周期缩放）的两个投影。想拿 Sha 去“验证” c，是循环论证。')

para('所以真正有信息量的量只剩两个：κ 与 c。κ 已经被证明与 Δ 无关，且它的来源是周期缩放，这一条可以算解决了。c 还缺一个能算的公式——现在只能通过 ρ/κ 或几何侧的极点识别去求，两者都要先算出点。下一号该攻的地方在这里：c 到底是什么的函数，它是不是某个 Selmer 群的阶，是不是某个局部因子的乘积。')

heading('8　边界', 1)

para('第一，h ≥ 7 的 139 个候选（|Δ| ≤ 3000）没跑。这一批的类域更高，algdep 的系数高度会显著上升，需要先做可靠性分级，不能直接沿用本轮的判据。')

para('第二，11 个 L = 0 的行。（Δ/89) = +1 与 w(E) = −1 合起来迫使 w(E^Δ) = +1，秩只能是偶数；L = 0 就意味着秩 ≥ 2。这些行的几何侧仍然“给出”一个 k（−46、−48、−50 之类），但那是 h = 6 且系数高度大时的伪关系，与本轮 75 行不是同一类证据，全部作废。')

para('第三，高系数行。−2227 的 H = 3787、−2563 的 H = 11702，几何识别的残差仍在 10⁻¹³⁰⁰ 量级，解析侧也独立给出同一整数，但这类行只能算“数值上没出错”，不能算“结构上已确认”。要把它们抬到与低系数行同等的地位，需要换一套不依赖 algdep 的读点办法。')

heading('附录 A　脚本', 1)

para('_tab80.gp / _tab80.res：86 行的一次性整合计算（解析 ρ、几何 k、扭曲线 Tamagawa、Sha），输出管道分隔表。_sha89.gp 是错口径的旧版，仅作留档，数值不可用。_c89wide.gp / .res 是解析侧的独立复算，_deg89c.gp / .res 是几何侧的独立复算，三者互为交叉验证。', size=10.5)

doc.save(OUT)
print('saved', OUT)
print('rows', len(rows), 'ok', len(ok), 'zero', len(zero), 'g1', len(g1), 'g2', len(g2))
print('cdist', dict(sorted(cd.items())))
print('shadist', dict(sorted(sha_dist.items())))
print('tam8', len(tam8))