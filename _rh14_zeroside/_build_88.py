# -*- coding: utf-8 -*-
"""88 号 docx"""
import math
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

B = r'C:\proj2\_rh14_zeroside'
OUT = B + r'\88_t被格子吃掉了.docx'


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def dop(n):
    k = 0
    while n % 2 == 0:
        n //= 2
    p = 3
    while p * p <= n:
        if n % p == 0:
            k += 1
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        k += 1
    return k


def tsf(n):
    return dop(n) + (1 if n % 2 == 0 else 0)


def chi2_sf(x):
    return math.erfc(math.sqrt(x / 2))


SUP = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
       '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'}


def fnum(x, nd=4):
    return ('%+.*f' % (nd, x)).replace('-', '−')


def fnum0(x, nd=4):
    return ('%.*f' % (nd, x)).replace('-', '−')


def fmtp(p):
    if p <= 0:
        return '0'
    m, e = ('%.1e' % p).split('e')
    return '%s×10%s' % (m, ''.join(SUP[ch] for ch in str(int(e))))


def pp(s):
    return sum(1 for r in s if r['sha'] % 2) / len(s)


def ci(s):
    p = pp(s); n = len(s)
    return '%.4f±%.4f(%d)' % (p, 1.96 * math.sqrt(p * (1 - p) / n), n)


def load(fn):
    rows, n0 = [], 0
    for ln in open(fn, encoding='utf-8'):
        f = ln.strip().split('|')
        if len(f) != 5:
            continue
        d = int(f[0])
        if f[1] == '0':
            n0 += 1
            continue
        rows.append(dict(N=-d, tam=int(f[2]), sha=int(f[3]) ** 2, t=tsf(-d),
                         e=min(v2(-d), 4), rb=int(f[4].split(',')[1])))
    return rows, n0


R37, n0_37 = load(B + r'\_c88_all.res')
R43, n0_43 = load(B + r'\_c8843_all.res')
R89, n0_89 = load(B + r'\_c8889_all.res')


def two(s):
    A = [r for r in s if r['t'] == 1]; Bb = [r for r in s if r['t'] >= 2]
    pa, pb = pp(A), pp(Bb)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(Bb))
    z = (pa - pb) / se
    return pa, len(A), pb, len(Bb), pa - pb, z, chi2_sf(z * z)


def zdiff(p1, n1, p2, n2):
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return (p1 - p2) / se


def cmh(rows, by=('e', 'tam')):
    num = den = 0.0
    cells = sorted(set((r['e'], r['tam']) for r in rows)) if len(by) == 2 else sorted(set(r['tam'] for r in rows))
    for c in cells:
        cell = [r for r in rows if (r['e'], r['tam']) == c] if len(by) == 2 else [r for r in rows if r['tam'] == c]
        A = [r for r in cell if r['t'] == 1]; Bb = [r for r in cell if r['t'] >= 2]
        if len(A) < 2 or len(Bb) < 2:
            continue
        a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
        a2 = sum(1 for r in Bb if r['sha'] % 2); n2 = len(Bb)
        Nn = n1 + n2; K = a1 + a2
        num += a1 - n1 * K / Nn
        den += n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
    z = num / math.sqrt(den)
    return z, chi2_sf(z * z), math.exp(2 * num / den)


# 关键统计
a37, na37, b37, nb37, d37, z37, p37 = two(R37)
a43, na43, b43, nb43, d43, z43, p43 = two(R43)
a89, na89, b89, nb89, d89, z89, p89 = two(R89)
zC37, pC37, _ = cmh(R37)
zC43, pC43, _ = cmh(R43)
zC89, pC89, _ = cmh(R89)

T1_37 = [r for r in R37 if r['tam'] == 1]
TG_37 = [r for r in R37 if r['tam'] > 1]
r0_37 = pp(TG_37)
T1_43 = [r for r in R43 if r['tam'] == 1]
TG_43 = [r for r in R43 if r['tam'] > 1]
TG_89 = [r for r in R89 if r['tam'] > 1]

# 十分位
ds = sorted(R37, key=lambda r: r['N'])
st = {}
for i, r in enumerate(ds):
    st.setdefault(min(9, i * 10 // len(ds)), []).append(r)
dec = []
for s in sorted(st):
    sub = st[s]
    A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
    dec.append((s, sub[0]['N'], sub[-1]['N'], pp(A), len(A), pp(Bb), len(Bb)))

# 表 1　规模
tab1 = [['曲线', '总行（L ≠ 0）', 'L = 0 行', 'L = 0 占比', '|Δ| 上界', 'tam 分布（非 1 部分）'],
        ['37a1', str(len(R37)), str(n0_37), '%.2f%%' % (100.0 * n0_37 / (len(R37) + n0_37)), '39988',
         '4: 2535，2: 773，8: 91，16: 61'],
        ['43a1', str(len(R43)), str(n0_43), '%.2f%%' % (100.0 * n0_43 / (len(R43) + n0_43)), '9995',
         '2: 864，8: 235，4: 121，16/32: 6'],
        ['89a1', str(len(R89)), str(n0_89), '%.2f%%' % (100.0 * n0_89 / (len(R89) + n0_89)), '9988',
         '2: 929，8: 380，32: 19']]

# 表 2　地基
tab2 = [['曲线', 'L ≠ 0 行数', 'Sha 非整平方', '残差最差'],
        ['37a1', str(len(R37)), str(sum(1 for r in R37 if r['rb'] > -80)), fnum0(max(r['rb'] for r in R37), 0)],
        ['43a1', str(len(R43)), str(sum(1 for r in R43 if r['rb'] > -80)), fnum0(max(r['rb'] for r in R43), 0)],
        ['89a1', str(len(R89)), str(sum(1 for r in R89 if r['rb'] > -80)), fnum0(max(r['rb'] for r in R89), 0)]]

# 表 3　边际
tab3 = [['曲线', 't = 1（n）', 't ≥ 2（n）', '差', 'z', 'p'],
        ['37a1（4×10⁴）', '%.4f (%d)' % (a37, na37), '%.4f (%d)' % (b37, nb37), fnum(d37), '%.2f' % z37, fmtp(p37)],
        ['37a1（10⁴，87 号）', '0.9247 (279)', '0.7630 (1038)', '+0.1617', '7.86', '3.9×10⁻¹⁵'],
        ['43a1（10⁴）', '%.4f (%d)' % (a43, na43), '%.4f (%d)' % (b43, nb43), fnum(d43), '%.2f' % z43, fmtp(p43)],
        ['89a1（10⁴）', '%.4f (%d)' % (a89, na89), '%.4f (%d)' % (b89, nb89), fnum(d89), '%.2f' % z89, fmtp(p89)]]

# 表 4　十分位
tab4 = [['十分位', '|Δ| 区间', 't = 1', 't ≥ 2', '差']]
for s, lo, hi, pa, na, pb, nb in dec:
    tab4.append(['S%d' % s, '%d–%d' % (lo, hi), '%.3f (%d)' % (pa, na), '%.3f (%d)' % (pb, nb), fnum(pa - pb, 3)])

# 表 5　两格模型
tab5 = [['t', 'n', 'tam = 1 占比 f₁', '观测', '预测 f₁ + (1−f₁)·0.6202', '差']]
for t in sorted(set(r['t'] for r in R37)):
    s = [r for r in R37 if r['t'] == t]
    f1 = len([r for r in s if r['tam'] == 1]) / len(s)
    pred = f1 + (1 - f1) * r0_37
    tab5.append([str(t), str(len(s)), '%.3f' % f1, '%.4f' % pp(s), '%.4f' % pred, fnum(pp(s) - pred)])

# 表 6　37a1 八格
tab6 = [['v₂(Δ)', 'tam', 'n', 'P(Sha 奇)', 't = 1', 't ≥ 2']]
for e, tm in sorted(set((r['e'], r['tam']) for r in R37)):
    cell = [r for r in R37 if r['e'] == e and r['tam'] == tm]
    A = [r for r in cell if r['t'] == 1]; Bb = [r for r in cell if r['t'] >= 2]
    tab6.append([str(e), str(tm), str(len(cell)), '%.4f' % pp(cell),
                 '%.3f (%d)' % (pp(A), len(A)) if A else '—',
                 '%.3f (%d)' % (pp(Bb), len(Bb)) if Bb else '—'])

# 表 7　例外格 (0,2) 的 t 细分 + (0,4) 对照
tab7 = [['格子', '曲线', 't = 1', 't = 2', 't = 3', 't ≥ 4']]
for lab, R, e, tm in (('(0, 2)', R43, 0, 2), ('(0, 2)', R89, 0, 2), ('(0, 4)', R37, 0, 4)):
    cell = [r for r in R if r['e'] == e and r['tam'] == tm]
    row = [lab, lab.replace('v₂=0, tam=2', '').strip() or '', '', '', '', '']
    nm = {id(R43): '43a1', id(R89): '89a1', id(R37): '37a1'}[id(R)]
    row = [lab, nm]
    for t in (1, 2, 3):
        s = [r for r in cell if r['t'] == t]
        row.append('%.3f (%d)' % (pp(s), len(s)) if s else '—')
    s = [r for r in cell if r['t'] >= 4]
    row.append('%.3f (%d)' % (pp(s), len(s)) if s else '—')
    tab7.append(row)

# 表 8　确定性格子
det = []
for lab, R in (('37a1', R37), ('43a1', R43), ('89a1', R89)):
    for e, tm in sorted(set((r['e'], r['tam']) for r in R)):
        cell = [r for r in R if r['e'] == e and r['tam'] == tm]
        if len(cell) >= 20 and all(r['sha'] % 2 for r in cell):
            det.append((lab, e, tm, len(cell)))
tab8 = [['曲线', 'v₂(Δ)', 'tam', '行数', 'v₂(#Sha) 分布']]
for lab, e, tm, n in det:
    tab8.append([lab, str(e), str(tm), str(n), '全 0'])
tab8.append(['合计', '', '', str(sum(x[3] for x in det)), '零例外'])

# 表 9　(3,2) 矛盾
tab9 = [['曲线', 'n', 'P(Sha 奇)', 'v₂(#Sha) = 0', '= 2', '= 4', '≥ 6']]
for lab, R in (('37a1', R37), ('89a1', R89)):
    cell = [r for r in R if r['e'] == 3 and r['tam'] == 2]
    dist = Counter(v2(r['sha']) for r in cell)
    tab9.append([lab, str(len(cell)), '%.4f' % pp(cell),
                 str(dist.get(0, 0)), str(dist.get(2, 0)), str(dist.get(4, 0)),
                 str(sum(v for k, v in dist.items() if k >= 6))])

# ---------- 排版 ----------
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
for a_ in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, a_, Cm(2.5))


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
    segs = text.split('**')
    for i, seg in enumerate(segs):
        if not seg:
            continue
        r = p.add_run(seg)
        set_run_font(r, cn=cn, size=size, bold=(bold or i % 2 == 1))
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
            if widths:
                cell.width = Cm(widths[j])
            p = cell.paragraphs[0]; pf = p.paragraph_format
            pf.first_line_indent = Pt(0); pf.left_indent = Pt(0); pf.right_indent = Pt(0)
            pf.space_before = Pt(1); pf.space_after = Pt(1); pf.line_spacing = 1.0
            if i < len(rows_) - 1:
                pf.keep_with_next = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val); set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if i == 0:
                shade(cell)
    sp = doc.add_paragraph(); spf = sp.paragraph_format
    spf.space_before = Pt(0); spf.space_after = Pt(0); spf.line_spacing = 1.0
    spf.first_line_indent = Pt(0)
    sr = sp.add_run(''); set_run_font(sr, size=6)


p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(14); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('88 号　t 被格子吃掉了')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('37a1 推到 4×10⁴：八格全平，只剩一格和一个矛盾')
set_run_font(r, cn='楷体', size=12)

para('87 号留了两条路：把 37a1 推到 4×10⁴，或者换一条 disc > 0 的曲线。这一号走第一条，并且顺手把另外两条曲线用同一支代码重跑了一遍——因为 87 号的“反号”要成立，必须三条曲线在同一支代码、同一支常数下比，否则比的是译码器差异。')
para('结果比预期更彻底：**t 在 37a1 上被 (v₂(Δ), tam) 这个格子完全吃掉**，边际 z = 15.17、格子内 z = 0.88。但同时冒出来两样东西，一个确定性格子（5 格 2137 行，零例外），一个同格矛盾（同一格在 37a1 与 89a1 上相反）。')

heading('1　数据与口径', 1)

para('37a1 从 10⁴ 推到 4×10⁴。分段按 |Δ| 切 10 段，每段 3000，另加 6 个 helper 进程去补后段——因为墙钟大致正比于 |Δ|（不是正比于行数），后段一段的代价抵前段三四段。16 进程、32 逻辑核，墙钟 30 分钟，共 5902 行原始记录。')
para('另外两条曲线用 87 号那支 kappa-free 代码重跑 1e4（16 进程、6 分钟）。这一步的目的是消掉译码器差异：86 号那批数据里 Sha 是用一支带分支的旧公式反推的，87 号证明了那支公式只在 43a1 上碰巧对。重跑之后，43a1 与 89a1 的判据数字与 86 号逐位吻合（0.5604 对 0.7471、0.5522 对 0.7274），说明 86 号的结果本身没错，只是口径不可迁移。')

caption('表 1　三条曲线的规模（统一 kappa-free 口径）')
table(tab1, widths=[1.6, 2.6, 2.0, 2.0, 1.8, 7.0], font=8.5)

para('37a1 的 Tamagawa 主力是 4（2535 行），43a1 是 2（864），89a1 也是 2（929）但一行 tam = 1 都没有。这三条曲线的 tam 分布几乎是互补的，这件事在 87 号里是障碍，在下面第 6 节变成了证据。')

heading('2　地基：7962 行 BSD rank 0，零例外', 1)

para('统一口径下逐行验 #Sha = L / Ω / tam 是否为精确整平方（Ω 取该 twist 极小模型的周期）：')

caption('表 2　逐行验（残差是 |q/tam − 整平方| 的二进制指数，−117 意味着一百多位的精度）')
table(tab2, widths=[2.6, 2.8, 2.8, 2.8], font=9.5)

para('三条曲线、7962 行，没有一个例外。这比 87 号的 1371 行宽了五倍多，而且现在三条曲线是同一支代码算的。**这条是后面所有论证的地基，不再依赖任何一支带分支的公式。**')

heading('3　主判据：边际 z = 15.17，全篇最强', 1)

caption('表 3　t = 1 对 t ≥ 2（P(Sha 奇)）')
table(tab3, widths=[3.6, 3.2, 3.2, 1.8, 1.4, 2.2], font=9.0)

para('37a1 在 4×10⁴ 上给 %.4f（999 行）对 %.4f（4318 行），差 %s，z = %.2f，p = %s。这是 73 号以来最强的一个信号，比 87 号在 1e4 上的 z = 7.86 翻了一倍。'
     % (a37, b37, fnum(d37), z37, fmtp(p37)))
para('按 |Δ| 十分位分层，十层十正，差别在 +0.140 到 +0.201 之间几乎不动：')

caption('表 4　|Δ| 十分位（37a1，4×10⁴）')
table(tab4, widths=[1.8, 3.6, 3.2, 3.2, 2.0], font=9.0)

para('MH 合并 OR = 6.71、z = 11.61、p = 3.7×10⁻³¹。到这里为止，一切都在说“t 就是那个变量”。')

heading('4　但它被一个二值变量吃干净了', 1)

para('把 37a1 按 tam 是否等于 1 切成两段：tam = 1 的 1857 行，P(Sha 奇) = 1.0000，零例外；tam > 1 的 3460 行，0.6202 ± 0.0162。于是整个边际结构可以写成一个两格模型：')

formula('P(Sha 奇) = f₁ + (1 − f₁) · 0.6202,　f₁ = P(tam = 1)')

para('t 只是通过 f₁ 进来。代入五层 t：')

caption('表 5　两格模型的预测（37a1）：观测对预测')
table(tab5, widths=[1.4, 2.0, 3.2, 2.2, 4.4, 1.8], font=9.0)

para('t = 1 到 4 四层，偏差都在 ±0.019 以内；只有 t = 5（26 行）给出 +0.188，那是小样本。CMH 按 (v₂(Δ), tam) 分层后，t 的效应是 z = %.2f、p = %s，边际是 15.17。'
     % (zC37, fmtp(pC37)))
para('**这就是 37a1 的全部结构：一个二值变量（tam 是否等于 1）加一个常数 0.62，t 在里面一点信息都没有。**85 号说“t 是那个变量”，86 号说“t ≥ 2 不是平的”，87 号说“t 是局部算术的影子”——现在可以给死结论了：在 37a1 上，t 是 tam = 1 这个指示变量的一条投影，投影系数由 Δ 的素因子个数决定，仅此而已。')

heading('5　八格表：这是 37a1 的全貌', 1)

caption('表 6　37a1 的 (v₂(Δ), tam) 八格（P(Sha 奇) 与 t 分层）')
table(tab6, widths=[1.8, 1.8, 1.8, 2.4, 3.0, 3.0], font=9.0)

para('八格里没有一格因 t 而分裂：tam = 1 的两格是常数 1；其余六格在 0.61 到 0.71 之间，格内 t = 1 与 t ≥ 2 的差最大 0.044（v₂ = 0、tam = 4 那一格，283 对 1753），全部不显著。')
para('注意 0.62 这个常数是跨格的：tam = 4（0.612–0.640）、tam = 16（0.643）、tam = 2（0.612）、tam = 8（0.714）都在 0.62 附近。也就是说，**Tamagawa 的具体值（2、4、8、16）除了“是不是 1”以外，对奇偶几乎没有影响**——这本身就是一条有用的负面结论：Sha 的 2-进结构不是由 c_p 的大小驱动的。')

heading('6　换曲线之后，t 在一格上还活着', 1)

para('87 号的“反号”是这么来的：37a1 的 t = 1 在 0.92，43a1 与 89a1 在 0.56。在 87 号那里我把 37a1 的抬升归给组成效应，把 43a1/89a1 的凹陷留下来当“曲线层面的真差别”。现在有了统一口径，这个说法要再分一次。')

caption('表 7　t 在格子内的细分（同 v₂、同 tam，只变 t）')
table(tab7, widths=[3.4, 1.8, 2.4, 2.4, 2.4, 2.4], font=9.0)

para('43a1 的 (v₂ = 0, tam = 2) 这一格：t = 1 给 0.559（272 行）、t = 2 给 0.758（327）、t = 3 给 0.951（81），单调上升。89a1 同一格：0.549（266）、0.667（336）、0.702（131），同向但缓。而 37a1 的对照格 (v₂ = 0, tam = 4)：t = 1 给 0.640、t ≥ 2 给 0.612，持平。')
para('关键是 89a1 那一行：**89a1 一行 tam = 1 都没有**，所以它的 t = 1 凹陷不可能由“t = 1 里塞满了 tam = 1”解释——组成效应在这里是零。这就是 87 号那个“反号”里真正活着的部分：在 (v₂ = 0, tam = 2) 这一格，ω(Δ) 每多一个素因子，Sha 为奇的概率就往上抬 10 到 20 个点。')
para('把三层都控住（v₂ × tam 分层）之后：43a1 的 CMH 是 z = %s、89a1 是 z = %s——不是伪影。而 37a1 是 z = %s。**同一个“格内 t 效应”，两条曲线有、一条没有。**'
     % (fnum0(zC43,2), fnum0(zC89,2), fnum0(zC37,2)))

heading('7　新东西：确定性格子', 1)

para('把每个格子的 v₂(#Sha) 分布打出来，有一类格子是恒等于 0 的（即 #Sha 恒为奇），而且不是“比例高”，是逐行成立：')

caption('表 8　确定性格子（v₂(#Sha) = 0 对格内每一行成立）')
table(tab8, widths=[2.2, 2.2, 2.0, 2.4, 4.4], font=9.0)

para('五格、2137 行、零例外。这张表比 87 号那条“tam = 1 ⇒ Sha 奇 608/608”硬，但也有个麻烦：**它不对称**。37a1 与 43a1 的确定性格子是 tam = 1，而 89a1 根本没有 tam = 1 的行，它的确定性格子是 (v₂ = 2, tam = 2) 和 (v₂ = 3, tam = 2)。')
para('所以规律不是“tam = 1 ⇒ 奇”，而是“某些格子 ⇒ 奇”。而 tam = 2 在 37a1 上并不确定（(3,2) 那一格是 0.612），在 43a1 上也不确定（(0,2) 是 0.56–0.76）。同一类格子，三条曲线三种行为。')

heading('8　一个矛盾，它指路了', 1)

caption('表 9　同一格 (v₂ = 3, tam = 2)：37a1 与 89a1 相反')
table(tab9, widths=[2.0, 1.8, 2.4, 3.0, 2.0, 2.0, 2.0], font=9.0)

para('773 行对 64 行，格子相同（2 处的分歧深度相同、Tamagawa 都是 2），一条给 0.612、v₂(#Sha) 从 0 一路铺到 8；另一条给 1.000、64 行全是 0。这不是样本量问题——按 0.612 算，64 行全偶的概率是 0.388⁶⁴，10⁻²⁶ 量级。')
para('于是 (v₂(Δ), tam) 这个网格不可能是最终的自变量。格子里还缺一样东西，而那样东西在两条曲线之间不同。最自然的候选是 2 处的局部根号 ε₂ 与 p | Δ 处的局部符号：三条曲线的全域符号都被“rank 0”锁成 +1，剩下的自由度全在局部分配里，而 37a1 是唯一 disc > 0 的（w_∞ = −1，约束的符号反过来）。')

heading('9　这一号关掉的', 1)

para('第一，**t 在 37a1 上死透了**：八格全平、CMH z = 0.88、两格模型四层误差 ≤ 0.019。85 号那条“台阶”到此为止，不再作为自变量使用；它能保留下来的唯一形态是“t 通过 f₁ 反映 tam = 1 的占比”。')
para('第二，**mod 8 死透了**。87 号里 43a1 给 p = 0.044、与 89a1 同向，曾留作候选。现在 t = 1 的 999 行上：N ≡ 3 mod 8 给 0.8928（513）、N ≡ 7 mod 8 给 0.9031（485），差 −0.010、z = −0.54、p = 0.59。样本量翻了 3.6 倍而效应归零，这是教科书式的小样本回归，84/85 号那条线索可以正式撤掉。')
para('第三，**74 号以来“P(Sha 奇) 应该随 |Δ| 或随 ω(Δ) 平滑变化”的期待可以撤掉了**。十分位十层几乎不动（+0.140 到 +0.201，无趋势），而格内变化是跳变（0.55 到 1.00）。这个量是离散的，不是光滑的。')

heading('10　剩下三样东西和 89 号', 1)

para('第一，**一个二值变量**：tam 是否等于 1。它在 37a1 上给 1857/1857，在 43a1 上给 91/91。这条已经被证到“无法更强”的地步：只要 tam = 1，Sha 就一定奇。')
para('第二，**一个常数**：tam > 1 时的 generic 值。37a1 是 0.6202 ± 0.0162，43a1 是 0.6868 ± 0.0260，89a1 是 0.6920 ± 0.0248。后两条互相吻合（差 0.15σ），与 37a1 差 4.8σ。37a1 恰好是唯一 disc > 0 的。但这条要打折：37a1 与另两条唯一重叠的格子是 (3,8)，给 0.714（91）对 0.642（137），z = 1.2，反而相符。所以“disc 符号”这个读数目前只有间接支持，没有格子内的直接证据。')
para('第三，**一格 ω 依赖**：(v₂ = 0, tam = 2) 上 43a1 从 0.559 升到 0.951、89a1 从 0.549 升到 0.702，37a1 在同构格 (0,4) 上是平的。')
para('加一个矛盾：同一格 (3,2)，37a1 给 0.612、89a1 给 1.000。')
para('89 号就一件事：**把 ε₂ 算出来。**具体地说，对每条曲线、每个 Δ，直接算 twist 的 2-进局部根号 ε₂（用 localrootnumber 或按 2-进类型手算），再看两件事：一是确定性格子（表 8 的五格 2137 行）是不是恰好等于“ε₂ 把某个符号锁死”的格子；二是 (3,2) 那个矛盾能不能被 ε₂ 的差别解释——37a1 的 w_∞ = −1 把全域约束反了过来，这是唯一一个已经看得见的候选差别。')
para('如果 ε₂ 解释不了，那就得承认 (v₂, tam) 这个网格本身选错了，转而直接算每个 p | Δ 的 c_p 与局部根号，把“格子”换成真正的局部模型。这两条路都不需要新曲线，成本是几个小时的局部计算。')

para('附录　数据与脚本。37a1 采集：_c88_1…16.gp（10 段 + 6 个 helper，输出 d|c|tam|√Sha|残差对），其中 4 段因与 helper 重叠被中止，合并去重后 5902 行；_merge88.py、_stat88.py、_stat88b.py、_stat88d.py、_stat88e.py、_stat88f.py。43a1/89a1 重跑：_c8843_1…8.gp、_c8889_1…8.gp（同模板，1e4），_merge88c.py、_stat88c.py，主数据 _c8843_all.res（1486 行）、_c8889_all.res（1507 行）。时间常数：单行代价约正比于 |Δ|，4×10⁴ 处约 1.5 行/秒/进程。', size=10.5)

doc.save(OUT)
print('saved', OUT, 'paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('37 %.4f/%d %.4f/%d %+.4f z=%.2f | cmh z=%.2f' % (a37, na37, b37, nb37, d37, z37, zC37))
print('43 cmh %.2f  89 cmh %.2f' % (zC43, zC89))
print('generic 37 %.4f 43 %.4f 89 %.4f' % (r0_37, pp(TG_43), pp(TG_89)))
print('det cells', det)