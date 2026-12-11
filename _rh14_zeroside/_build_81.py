# -*- coding: utf-8 -*-
"""生成 81 号 docx：c 的函数性"""
import math
from collections import Counter, defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r'C:\proj2\_rh14_zeroside\_c81b.res'
OUT = r'C:\proj2\_rh14_zeroside\81_c的函数性_一条L值就够了.docx'

rows = []
for ln in open(SRC, encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if not ln.startswith('-'):
        continue
    f = ln.split('|')
    if len(f) == 4:
        rows.append((int(f[0]), int(f[1]), int(f[2]), f[3]))
nz = [r for r in rows if r[1] > 0]
zero = [r for r in rows if r[1] == 0]
N, NZ = len(rows), len(nz)
cmax = max(r[1] for r in nz)
dmax = [r[0] for r in nz if r[1] == cmax][0]
hmax = max(r[2] for r in rows)
worst = min(int(r[3]) for r in nz)

bins = [(4, 16), (16, 64), (64, 256), (256, 1024), (1024, 2048),
        (2048, 4096), (4096, 8192), (8192, 10000)]
btab = [['|Δ| 区间', '行数', 'L≠0', 'L=0', 'max c', 'mean c', 'mean c²', 'log|Δ|']]
for lo, hi in bins:
    tot = [r for r in rows if lo <= -r[0] < hi]
    sel = [r for r in nz if lo <= -r[0] < hi]
    if not sel:
        continue
    btab.append(['%d–%d' % (lo, hi), str(len(tot)), str(len(sel)), str(len(tot) - len(sel)),
                 str(max(r[1] for r in sel)),
                 '%.2f' % (sum(r[1] for r in sel) / len(sel)),
                 '%.2f' % (sum(r[1] ** 2 for r in sel) / len(sel)),
                 '%.2f' % math.log(math.sqrt(lo * hi))])

cd = Counter(r[1] for r in nz)
ctab = [['c'] + [str(i) for i in range(1, 10)]]
ctab.append(['行数'] + [str(cd.get(i, 0)) for i in range(1, 10)])
ctab.append(['占比'] + ['%.1f%%' % (100 * cd.get(i, 0) / NZ) for i in range(1, 10)])
ctab2 = [['c'] + [str(i) for i in range(10, 19)]]
ctab2.append(['行数'] + [str(cd.get(i, 0)) for i in range(10, 19)])

sp = [(256, 512), (512, 1024), (1024, 2048), (2048, 4096), (4096, 6144), (6144, 10000)]
sptab = [['|Δ| 窗口', '行数', 'Spearman(h, c²)']]
def spear(xs, ys):
    n = len(xs)
    def rank(v):
        s = sorted(range(n), key=lambda i: v[i]); r = [0] * n
        for k, i in enumerate(s): r[i] = k
        return r
    rx, ry = rank(xs), rank(ys)
    mx = sum(rx) / n; my = sum(ry) / n
    num = sum((rx[i] - mx) * (ry[i] - my) for i in range(n))
    den = math.sqrt(sum((v - mx) ** 2 for v in rx) * sum((v - my) ** 2 for v in ry))
    return num / den if den else 0.0
for lo, hi in sp:
    seg = [(r[0], r[1], r[2]) for r in nz if lo <= -r[0] < hi]
    sptab.append(['%d–%d' % (lo, hi), str(len(seg)),
                  '%+.3f' % spear([s[2] for s in seg], [s[1] ** 2 for s in seg])])

big = sorted([(r[0], r[1], r[2]) for r in nz if r[1] >= 13], key=lambda t: t[0])
bigtab = [['Δ', 'h', 'c', 'c²']]
for d, c, h in big:
    bigtab.append(['−%d' % -d, str(h), str(c), str(c * c)])

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
for a in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, a, Cm(2.5))


def set_run_font(run, cn='宋体', en='Times New Roman', size=12, bold=False):
    run.font.name = en; run.font.size = Pt(size); run.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._element.get_or_add_rPr()
    rF = rPr.find(qn('w:rFonts'))
    if rF is None:
        rF = OxmlElement('w:rFonts'); rPr.append(rF)
    rF.set(qn('w:eastAsia'), cn); rF.set(qn('w:ascii'), en); rF.set(qn('w:hAnsi'), en)


def para(text, cn='宋体', size=12, bold=False, indent=True, before=0, after=0, spacing=1.5):
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    pf.line_spacing = spacing; pf.first_line_indent = Pt(24) if indent else Pt(0)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text); set_run_font(r, cn=cn, size=size, bold=bold)
    return p


def heading(text, level=1):
    sizes = {1: 16, 2: 14, 3: 12}; bef = {1: 14, 2: 11, 3: 9}; aft = {1: 6, 2: 5, 3: 4}
    p = doc.add_paragraph(style='Heading %d' % level); pf = p.paragraph_format
    pf.space_before = Pt(bef[level]); pf.space_after = Pt(aft[level])
    pf.line_spacing = 1.5; pf.first_line_indent = Pt(0); pf.keep_with_next = True
    r = p.add_run(text); set_run_font(r, cn='黑体', size=sizes[level], bold=True)
    return p


def formula(text, size=11.5):
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.first_line_indent = Pt(0); pf.space_before = Pt(5); pf.space_after = Pt(5)
    pf.line_spacing = 1.3; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); set_run_font(r, cn='宋体', size=size)
    return p


def caption(text):
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.first_line_indent = Pt(0); pf.space_before = Pt(5); pf.space_after = Pt(3)
    pf.line_spacing = 1.0; pf.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); set_run_font(r, cn='宋体', size=10.5)
    return p


def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def table(rows_, widths=None, font=9.0):
    t = doc.add_table(rows=len(rows_), cols=len(rows_[0]))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    for i, row in enumerate(rows_):
        tr = t.rows[i]; trPr = tr._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if i == 0:
            trPr.append(OxmlElement('w:tblHeader'))
        for j, val in enumerate(row):
            cell = tr.cells[j]; cell.vertical_alignment = 1
            if widths: cell.width = Cm(widths[j])
            p = cell.paragraphs[0]; pf = p.paragraph_format
            pf.first_line_indent = Pt(0); pf.left_indent = Pt(0); pf.right_indent = Pt(0)
            pf.space_before = Pt(1); pf.space_after = Pt(1); pf.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val); set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if i == 0: shade(cell)


p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(16); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('81 号　c 的函数性：它没有自己的函数性，它就是中心 L 值的平方根')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('κ 恒定把 c 降成一条 L 值；%d 行算到 |Δ| ≤ 10⁴，c 无界（max %d），且与类数反相关' % (N, cmax))
set_run_font(r, cn='楷体', size=12)

para('一句话：这一号先把问题改写——c 不存在独立的“函数性”，因为 c² 精确等于 Tamagawa 积与 Sha 之积的一半；再用 κ 恒定这个杠杆，把 c 从“要算类域、要读点”降成“一条 L 值”，于是样本从 86 行推到 %d 行，c 一路涨到 %d，“c 有界”彻底作废。' % (N, cmax))

heading('1　问题被改写', 1)

para('上一号结尾说“该攻 c 的函数性”。攻之前得先问：c 有自己的函数性吗？把两条已有的恒等式叠起来就能回答。')

para('第一条是 80 号的 ρ = κc²，其中 ρ = √|Δ|·L(E^Δ,1)/Ω(E)。第二条是扭曲线自身的秩 0 BSD，即 ρ·(κ/2) = #Sha·∏c_p。消掉 ρ：')

formula('c² = ∏_p c_p(E^Δ) · #Sha(E^Δ) / 2')

para('这条式子里没有类数、没有模符号、没有点。也就是说，在秩 0 的扭曲线上，c 完全由局部 Tamagawa 数与 Sha 决定。再借 ∏c_p 只取 2 或 8（80 号已证），得到最干净的形状：')

formula('∏c_p = 2 时 c = √(#Sha)；∏c_p = 8 时 c = 2√(#Sha)')

para('所以“c 是什么的函数”这个问法本身有毛病。c 是 #Sha 的平方根，乘一个由局部 2-因子决定的 {1, 2}。想知道 c 的规律，等价于想知道 #Sha 的规律——而后者就是 BSD 猜想本身。这一号之后不该再把 c 当成一个独立的算术对象去猜它的闭式。')

heading('2　κ 恒定不是巧合，是定理的内容', 1)

para('80 号把 Ω(E^Δ)·√|Δ| = C 当成经验事实记下来，弥散 7×10⁻⁷⁷。这一号要说清它的来源：Waldspurger 的公式在 Ω(E) 归一化下，每个判别式带一个局部因子，对 p | Δ 且 p ∤ N 的素数局部因子等于 1。')

para('89a1 的 N = 89 是素数，而且“(Δ/89) = +1”这个筛选条件恰好排除了 89 | Δ 的情形——89 在 K 里分裂而不是分歧。于是全部局部因子都是 1，常数只能与 Δ 无关。C 恒定不是数值巧合，是筛选条件的副产品。')

para('这一点值得记下来，因为它解释了 79 号那个“靠离散性定 κ”的步骤为什么能成功：κ 本来就没有自由度，拟合只是把一个恒等式读出来。')

heading('3　杠杆：几何侧全部作废', 1)

para('C 恒定之后，算 c 只需要一条 L 值：')

formula('c = round( √( √|Δ| · L(E^Δ,1) / (Ω(E)·κ) ) )')

para('不需要 b 分支、不需要模符号求和、不需要 algdep 拟合极小多项式、不需要识别极点。79 号那套机器——类域次数、系数高度、复点、伪关系——全部退出。78 号说过“判据是系数高度不是残差”，那句话现在只剩历史意义：一旦改用 L 值，根本不会产生需要判高度的对象。')

para('代价只有一项：每条 L 值随 |Δ| 线性变慢。实测 |Δ| ≤ 1500 时 0.14 秒一行，推到 10⁴ 平均 1 秒一行，%d 行共 26 分钟。这个代价换来的是 h 不再有任何上限——本轮最大类数 h = %d，残差仍在 10⁻¹¹⁹。' % (N, hmax))

para('顺带说一句：80 号把“h ≥ 7 的 139 个未跑”列为边界，理由是高次 algdep 会失控。现在这个边界不存在了——不是被绕开，是被证明不必要。')

heading('4　规模数据', 1)

para('筛选条件：(Δ/89) = +1、Δ 基本判别式、|Δ| ≤ 10⁴。共 %d 行，其中 L ≠ 0 的 %d 行（%.1f%%），L = 0 的 %d 行（%.1f%%）。判据残差全部 ≤ 10⁻¹¹⁹，最大 c = %d，出现在 Δ = %d。' % (N, NZ, 100 * NZ / N, len(zero), 100 * len(zero) / N, cmax, dmax))

caption('表 1　按 |Δ| 的二进制分箱')
table(btab, widths=[2.6, 1.5, 1.5, 1.5, 1.8, 1.8, 2.0, 1.8])

para('均值一列是这一号最要紧的证据：mean c² 从 5.7 一路涨到 25.6，跨了 4 个对数单位；max c 从 5 涨到 18。“c ≤ 11”是 80 号那 86 行造成的区间假象，不是结构。')

caption('表 2　c 的频次（c ≤ 9）')
table(ctab, widths=[1.8] + [1.6] * 9)
caption('表 3　c 的频次（c ≥ 10）')
table(ctab2, widths=[1.8] + [1.6] * 9)

para('分布单调下降：c = 1 占 %.1f%%，c = 2 占 %.1f%%，之后逐级衰减，尾巴一直拖到 %d。没有周期性、没有只取奇/偶、没有 2 的幂结构。' % (100 * cd[1] / NZ, 100 * cd[2] / NZ, cmax))

caption('表 4　c ≥ 13 的全部行')
table(bigtab, widths=[3.2, 2.0, 2.0, 2.4], font=8.5)

heading('5　一条没解释的反相关', 1)

para('控制 |Δ| 之后，c² 与类数 h 呈系统性负相关。分段 Spearman 系数如下。')

caption('表 5　分段 Spearman(h, c²)')
table(sptab, widths=[4.0, 2.4, 4.4])

para('六个窗口全部为负，落在 −0.19 到 −0.29，样本合计逾千行，不可能是噪声。把 log c² 对 log|Δ| 与 log h 做回归（%d 行）得' % len(nz))

formula('log c² = −1.444 + 0.688·log|Δ| − 0.674·log h,    R² = 0.139')

para('两个系数近乎相消：因为 h ~ √|Δ|，0.688·log|Δ| − 0.674·log h ≈ 0.35·log|Δ|，与只用 log|Δ| 拟合出的 0.43 一致。所以“c² 涨得比对数慢”和“c² 随 h 下降”这两句话，在数据上分不开。')

para('值得强调：这条反相关与前面所有恒等式都不冲突，因为 c 是由 L 值唯一确定的，反相关说的是“L(E,χ_Δ,1) 在固定 |Δ| 下与 h(Δ) 反着走”。这是一个关于两个 L 函数联合分布的经验事实，我们没有任何机制解释它。同时另有一条反向的弱结构：c² 随 |Δ| 的素因子个数 ω 上升（|Δ| ∈ [4096,10⁴) 内，ω = 1,2,3,4 的 mean c² 依次是 17.1、23.9、28.0、33.4）。两条合起来看，c 的大小更像被 Δ 的局部分裂型控制，而不是被类数控制——但这句话目前只是数据形状，不是定理。')

heading('6　结论', 1)

para('第一，c 没有独立的函数性。c² = ∏c_p·#Sha/2 是恒等式，c 是 #Sha 的平方根乘一个 {1,2}。任何“c = f(Δ)”的猜测都等价于给 #Sha 找闭式，也就是在做 BSD。')

para('第二，κ 恒定的来源是 Waldspurger 的局部因子在 p ∤ N 处为 1，加上 89 分裂。它不是拟合出来的常数，是可以算的：κ = 2C/Ω(E)。')

para('第三，c 无界且在长。%d 行、max |Δ| = 10⁴，c 到 %d，均值涨了四倍半。80 号那个“c ≤ 11”的天花板已经塌了。' % (N, cmax))

para('第四，唯一还没解释的结构是 c² 与 h 的反相关，以及它与 ω 的正相关。这两条是目前仅有的、不来自恒等式的经验规律，也是下一步唯一值得攻的地方：如果 c 的大小真被 Δ 的局部分裂型控制，那就应该能在 p | Δ 的局部因子里读出来，而不必算全局的 L 值。')

heading('附录 A　脚本', 1)

para('_c81b.gp / _c81b.res：%d 行主计算，一行一条 L 值，输出 d|c|h|残差。_stat81.py、_stat81b.py、_stat81c.py、_stat81d.py 分别是分箱统计、增长拟合、ω 与 2-进结构、回归与分段 Spearman。_bench81.gp 是 232 行的计时基准（0.14 秒/行，|Δ| ≤ 1500）。80 号用的几何侧脚本本轮不再调用。' % N, size=10.5)

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('N', N, 'NZ', NZ, 'cmax', cmax, 'hmax', hmax)