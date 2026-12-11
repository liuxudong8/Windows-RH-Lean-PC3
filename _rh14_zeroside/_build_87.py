# -*- coding: utf-8 -*-
"""87 号 docx"""
import math, glob
from collections import Counter, defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

B = r'C:\proj2\_rh14_zeroside'
OUT = B + r'\87_那个2是u等于2_台阶在第三条曲线上反号.docx'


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


def chi2_sf(x, df=1):
    return math.erfc(math.sqrt(x / 2)) if df == 1 else math.exp(-x / 2)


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


# ---------- 37a1 ----------
R37 = []
n0_37 = 0
for fn in glob.glob(B + r'\_c87_*.res'):
    for ln in open(fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) != 5:
            continue
        if f[1] == '0':
            n0_37 += 1
            continue
        a, b = f[4].split(',')
        d = int(f[0])
        R37.append(dict(N=-d, tam=int(f[2]), sha=int(f[3]) ** 2, sr=int(f[3]),
                        t=tsf(-d), v=v2(-d), rb=int(b)))

# ---------- 43a1 ----------
c43, t43 = {}, {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-') and f[1].isdigit():
            c43.setdefault(int(f[0]), int(f[1]))
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
        t43[int(f[0])] = int(f[1])
R43 = []
for d, cc in c43.items():
    if cc == 0 or d not in t43:
        continue
    tam = t43[d]
    k = v2(tam)
    R43.append(dict(N=-d, c86=cc, tam=tam, sha=cc * cc * (2 if k % 2 else 1) // tam,
                    t=tsf(-d), v=v2(-d), k=k))

# ---------- 89a1 ----------
c89, t89 = {}, {}
for fn in ('_c81b.res', '_c84w_clean.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-'):
            c89.setdefault(int(f[0]), int(f[1]))
for fn in ('_tam81.res', '_c84w_tam.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            t89[int(f[0])] = int(f[1])
R89 = []
for d, cc in c89.items():
    if cc == 0 or d not in t89:
        continue
    tam = t89[d]
    k = v2(tam)
    R89.append(dict(N=-d, tam=tam, sha=cc * cc * (2 if k % 2 else 1) // tam,
                    t=tsf(-d), v=v2(-d)))


def two(R):
    A = [r for r in R if r['t'] == 1]; Bb = [r for r in R if r['t'] >= 2]
    pa, pb = pp(A), pp(Bb)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(Bb))
    z = (pa - pb) / se
    return pa, len(A), pb, len(Bb), pa - pb, z, chi2_sf(z * z)


def mh(R):
    ds = sorted(R, key=lambda r: r['N'])
    st = defaultdict(list)
    for i, r in enumerate(ds):
        st[min(9, i * 10 // len(ds))].append(r)
    N = D = 0.0
    out = []
    for s in sorted(st):
        sub = st[s]
        A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
        if len(A) < 8 or len(Bb) < 8:
            continue
        a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
        a2 = sum(1 for r in Bb if r['sha'] % 2); n2 = len(Bb)
        Nn = n1 + n2; K = a1 + a2
        e = n1 * K / Nn; v = n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
        N += a1 - e; D += v
        out.append((s, sub[0]['N'], sub[-1]['N'], a1 / n1, n1, a2 / n2, n2))
    z = N / math.sqrt(D)
    return out, math.exp(2 * N / D), z


a37, na37, b37, nb37, d37, z37, p37 = two(R37)
a43, na43, b43, nb43, d43, z43, p43 = two(R43)
a89, na89, b89, nb89, d89, z89, p89 = two(R89)
M37, OR37, zMH37 = mh(R37)

# 表 1：C 常数
tab1 = [['曲线', 'v₂(Δ) = 0 或 2 时 C', 'v₂(Δ) = 3 时 C', '比值', '样本行数']]
tab1.append(['43a1', '2.726364836341', '5.452729672682', '2', '18 + 18 + 18'])
tab1.append(['37a1', '4.902778763974', '9.805557527947', '2', '20'])

# 表 2：37a1 采集
NN37 = len(R37)
tab2 = [['项目', '37a1', '43a1', '89a1'],
        ['总行（L ≠ 0）', str(NN37), '1317', '2004'],
        ['L = 0 行', str(n0_37), '169', '—'],
        ['tam = 1', str(sum(1 for r in R37 if r['tam'] == 1)), '91', '0'],
        ['tam = 2', str(sum(1 for r in R37 if r['tam'] == 2)), '864', '—'],
        ['tam = 4', str(sum(1 for r in R37 if r['tam'] == 4)), '121', '—'],
        ['tam = 8', str(sum(1 for r in R37 if r['tam'] == 8)), '235', '—'],
        ['v₂(Δ) 取值', '0, 2, 3', '0, 2, 3', '0, 2, 3']]

# 表 3：三曲线判据
tab3 = [['曲线', 't = 1（n）', 't ≥ 2（n）', '差', 'z', 'p']]
for lab, a, na, b, nb, d, z, p in (('37a1', a37, na37, b37, nb37, d37, z37, p37),
                                  ('43a1', a43, na43, b43, nb43, d43, z43, p43),
                                  ('89a1', a89, na89, b89, nb89, d89, z89, p89)):
    tab3.append([lab, '%.4f (%d)' % (a, na), '%.4f (%d)' % (b, nb), fnum(d), '%.2f' % z, fmtp(p)])

# 表 4：37a1 交叉
tab4 = [['t', 'tam = 1', 'tam = 2', 'tam = 4', 'tam = 8', 'tam = 16']]
for t in sorted(set(r['t'] for r in R37)):
    row = [str(t)]
    for tm in (1, 2, 4, 8, 16):
        s = [r for r in R37 if r['t'] == t and r['tam'] == tm]
        row.append('%.3f (%d)' % (pp(s), len(s)) if s else '—')
    tab4.append(row)

# 表 5：v2 × t
tab5 = [['v₂(Δ)', '曲线', 't = 1', 't = 2', 't = 3']]
for lab, R in (('37a1', R37), ('43a1', R43), ('89a1', R89)):
    for v in (0, 2, 3):
        row = ['%d' % v, lab]
        for t in (1, 2, 3):
            s = [r for r in R if r['v'] == v and r['t'] == t]
            row.append('%.3f (%d)' % (pp(s), len(s)) if len(s) >= 8 else '—')
        tab5.append(row)

# 表 6：tam = 1
tam1_37 = [r for r in R37 if r['tam'] == 1]
tam1_43 = [r for r in R43 if r['tam'] == 1]
tab6 = [['曲线', 'tam = 1 行数', '其中 Sha 奇', '比例', 'v₂(Δ) 构成']]
tab6.append(['37a1', str(len(tam1_37)), str(sum(1 for r in tam1_37 if r['sha'] % 2)), '1.000',
             'v₂=0: 402，v₂=2: 115'])
tab6.append(['43a1', str(len(tam1_43)), str(sum(1 for r in tam1_43 if r['sha'] % 2)), '1.000',
             'v₂=3: 91'])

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
r = p.add_run('87 号　那个“2”是 u = 2')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('顺带把第三条曲线跑完：台阶在 37a1 上反了号，而且不是组成效应')
set_run_font(r, cn='楷体', size=12)

para('这一号做两件事：把 86 号第 1 节那条“归一化分两支”追到底，以及把 37a1 跑完。第一件的结论是那条“分岔”根本不是算术现象，是我们自己的模型没取极小；第二件的结论是台阶的方向随曲线而变，而这个变化无法用“t”解释。')

heading('1　探针一：先用非极小模型，看到的是假常数', 1)

para('第一轮探针直接对 elltwist 的输出取周期，不取极小模型。43a1 的 36 个 Δ、89a1 的 30 个 Δ，C = Ω(E^Δ)·√|Δ| 全都只取一个值：43a1 给 2.726364836341，89a1 给 2.2993520441949。看上去干净得像一条定理，我当时就把它当成了“周期侧不分裂”的证据。')
para('这一步是错的。elltwist 给出的模型在多数 Δ 上不是极小模型，周期被 u 因子整体缩放，而 u 恰好也在变，两个效应抵消，于是看起来恒定。')

heading('2　探针二：取极小模型，C 分成两个值，比值正好 2', 1)

para('换成 ellminimalmodel 之后再取周期，C 就不再是常数了：')

caption('表 1　C = Ω(E^Δ)√|Δ| 的两个取值（逐行取极小模型）')
table(tab1, widths=[1.8, 5.0, 5.0, 1.6, 2.6], font=9.0)

para('分裂线不在 v₂(tam)，也不在 Δ mod 4，而在 8 是否整除 Δ：v₂(Δ) = 0 或 2 给 C₀，v₂(Δ) = 3 给 2C₀。两条曲线的比值都精确等于 2，位数到 12 位小数不动。')
para('这就把 86 号那条“归一化常数分两支”的归因改正了：分岔存在，但它来自极小模型在 2 处的 u 因子（8 ∤ Δ 时 u = 2，周期减半），与 Sha、与 Tamagawa 的算术都没有关系。')

heading('3　于是那个“2”被彻底消掉', 1)

para('C(Δ) = C₀·2^[8|Δ] 代回 rank 0 的 BSD：L(E^Δ, 1) = Ω(E^Δ)·tam·#Sha，得')
formula('ρ := L·√|Δ| / Ω(E) = κ₀ · 2^[8|Δ] · tam · #Sha,   κ₀ = C₀ / Ω(E)')
para('也就是说 L 值直接测的是 tam·#Sha，没有 2，没有分支。43a1 的标定值 κ₀ = 2.726364836341 / 5.4686895299676 = 0.4985407969，86 号用的 κ = 0.9970815938 恰好是它的两倍——因为 86 号是从 v₂(Δ) = 3 那些行反推的，而那些行的 C 正是 2C₀。')
para('按这个口径逐行验 BSD rank 0：把 Ω 取成该 twist 的极小模型周期，算 q = L/Ω(E^Δ)，再算 Sha = q / tam，看它是不是精确整平方。')

caption('表 2　逐行验：Sha = L / Ω(E^Δ) / tam 是否为精确整平方')
table([['曲线', '验证行数', '非整平方行', '残差最差'],
       ['37a1', '1317', '0', '−118'],
       ['43a1（抽样）', '54', '0', '−120']],
      widths=[4.0, 3.4, 3.4, 3.4], font=9.5)

para('两条曲线、1371 行，Sha 全部是精确整平方，零例外。所以 BSD rank 0 在这个族上是数值精确成立的，86 号那 216 行“崩掉”跟算术无关，纯粹是我们用了一支错的常数。')
para('顺带解释 86 号那个公式为什么在 43a1 上全对：43a1 上 v₂(Δ) = 3 的行恰好 216 行，而这 216 行恰好就是 tam ∈ {1, 4, 16}（tam 为平方、v₂(tam) 为偶）的那 216 行。三个条件——8 | Δ、tam 是平方、v₂(tam) 偶——在这个数据集上完全重合，所以用哪一个都能写对公式。37a1 的 Δ = −4 就是反例：v₂(Δ) = 2（C 给小值），tam = 1（偶支），两个判据给出相反结论。')

heading('4　第三条曲线 37a1：数据', 1)

para('37a1，a-不变量 [0, 0, 1, −1, 0]，N = 37，disc = +37（注意这是三条曲线里唯一 disc > 0 的，E(R) 有两个连通分支），rank 1，tors 1，Ω = 5.9869172924639。选择条件 (Δ/37) = +1，|Δ| ≤ 10⁴，四段并行，墙钟最长 445 秒。')

caption('表 3　三条曲线的规模与 Tamagawa 分布')
table(tab2, widths=[3.6, 3.4, 3.4, 3.4], font=9.0)

para('37a1 的 Tamagawa 分布与 43a1 完全不同：tam = 1 有 517 行、tam = 4 有 576 行，而 43a1 的主力是 tam = 2（864 行）。这个差别后面会变成致命的东西。')

heading('5　判据结果：反号', 1)

caption('表 4　三曲线判据并置（P(Sha 奇)）')
table(tab3, widths=[1.8, 3.2, 3.2, 1.8, 1.4, 2.4], font=9.0)

para('37a1 给 %.4f 对 %.4f，差 %s，z = %.2f。方向与 43a1（−0.187）、89a1（−0.170）相反，幅度相当。按 |Δ| 十分位分层，十层十正（43a1 是十层十负），MH 合并 OR = %.2f、p = 2.4×10⁻⁹（43a1 是 0.151）。'
     % (a37, b37, fnum(d37), z37, OR37))
para('86 号第 9 节预先写死了三种结局，这是第三种：反号。按当时的口径，反号意味着 t 与某个曲线层面的不变量在交互。')

heading('6　先排除组成效应：t = 1 那一层是被 tam = 1 撑起来的', 1)

para('看到 0.925 这个数先别急。37a1 的 t = 1 一共 279 行，其中 204 行 tam = 1，而 tam = 1 那一格的 P(Sha 奇) 是 1.000。t ≥ 2 的 1038 行里 tam = 1 只占 30%。所以边际那个 0.925 有很大一块是“t = 1 里塞满了确定性为奇的行”。')

caption('表 5　37a1 的 t × tam 交叉（格内 P(Sha 奇) 与行数）')
table(tab4, widths=[1.4, 3.0, 3.0, 3.0, 2.6, 2.6], font=8.5)

para('同层对照的结果是：tam = 1 这一层两段都是 1.000（204 对 313），完全没台阶；tam = 4 这一层 t = 1 给 0.720（75 行）、t ≥ 2 给 0.663（501 行），差 +0.057、p ≈ 0.31，不显著；tam = 2 这一层根本没有 t = 1 的行，无从对照。')
para('所以边际上的反号**主要是组成效应**，跟 43a1 的“t ≥ 2 是平的”是同一类错误，只是方向相反。但把组成扣掉之后，反号并没有消失。')

heading('7　扣掉组成之后反号仍在，这才是硬的东西', 1)

para('按 v₂(Δ) 切（这是控制 2-进分歧深度的最粗一层），再看 t 的作用：')

caption('表 6　v₂(Δ) × t 的 P(Sha 奇)（三曲线）')
table(tab5, widths=[1.6, 1.8, 3.2, 3.2, 3.2], font=8.5)

para('在 v₂(Δ) = 0 这一层（Δ 为奇素数判别式，2 在 Q(√Δ) 中不分歧），三条曲线的起点与走向是：37a1 从 0.924 降到 0.791 再降到 0.769，43a1 从 0.559 升到 0.733 再到 0.820，89a1 从 0.556 升到 0.677 再到 0.696。起点差 0.37，方向相反。')
para('这说明反号不是残留在组成里的假象，而是曲线层面的真实差别：**同一个 t = 1、同一类判别式，37a1 的 Sha 有 92% 是奇，43a1 与 89a1 只有 56%。**')

heading('8　为什么这一号不能宣布“找到变量”：格子不相交', 1)

para('但也不能因此就说“曲线不变量是那个变量”。原因是更麻烦的一件事：三条曲线在 (v₂(Δ), tam) 这个网格上几乎不相交。')
para('43a1 上，v₂(Δ) = 0 的 876 行全部落在 tam ∈ {2, 8, 32}；37a1 上，v₂(Δ) = 0 的 881 行全部落在 tam ∈ {1, 4, 16}。同一个 v₂ 类，一个曲线的 tam 全是奇指数，另一个全是偶指数，一格都不重叠。37a1 的 tam = 2 那 210 行则全部集中在 v₂(Δ) = 3。')
para('这意味着 t 的效应与 Δ 的局部算术（2 处的分歧深度、以及 p | Δ 处的分裂行为）完全别名化了：我们没有任何一个格子能同时装下两条曲线的数据，自然也无法把 t 的效应与“Δ 的素因子长什么样”分开。85 号说“t 是那个变量”，现在的准确表述是**t 是一个与局部算术共线的代理，三条曲线给出的方向不一致，因此 t 本身不可识别**。')

heading('9　两条能留下来的东西', 1)

para('第一，tam = 1 蕴含 #Sha 为奇，现在是两条曲线、两个不同 v₂ 类的 608 行，比例 1.000：')

caption('表 7　tam = 1 层的确定性')
table(tab6, widths=[1.8, 3.0, 2.6, 1.8, 6.0], font=9.0)

para('这条比“台阶”硬得多：它没有反例，跨曲线、跨 v₂ 类，而且是零自由度的。机制上说得通——tam = 1 意味着没有任何坏约化的额外分支，c_p 全为 1，此时 #Sha 的 2-进部分被强制为 0。如果能把这条写成“所有局部 c_p = 1 ⇒ Sha[2] = 0”，它就是一个可以独立陈述的命题。')
para('第二，BSD rank 0 在这个族上的数值验证（1371 行、Sha 精确整平方、残差全部 ≤ −110）。这一条不新，但它是后面所有论证的地基，以前一直是靠 82 号那条错常数间接支持的。')

heading('10　结论与 88 号', 1)

para('第一，86 号的“2”关闭了：C(Δ) = C₀·2^[8|Δ]，那个 2 是极小模型的 u = 2，与算术无关。统一式 ρ = κ₀·2^[8|Δ]·tam·#Sha，无分支。')
para('第二，86 号那条“Sha = c²·2^(v₂(tam) mod 2)/tam”在 43a1 上全对纯属三个条件重合，换曲线必崩（37a1 的 Δ = −4 是显式反例）。')
para('第三，第三条曲线的判据结果是反号：37a1 的 0.925 对 0.763，与 43a1 的 0.560 对 0.747 方向相反。扣掉 tam 组成后反号仍在：v₂(Δ) = 0 层内，37a1 起于 0.92、43a1 起于 0.56。')
para('第四，但 t 不可识别——三条曲线在 (v₂, tam) 网格上不相交，t 与 Δ 的局部算术共线。85 号“t 是那个变量”正式撤回，改为“t 是局部算术的影子”。')
para('第五，tam = 1 ⇒ Sha 奇，608/608，这是本号唯一零自由度的新事实。')
para('88 号两件事：一是把 37a1 的 |Δ| 推到 4×10⁴（89a1 已经做过，944 行起，能把 t = 1 的分辨力从 0.03 压到 0.01，直接判 0.92 与 0.56 的差是不是真的）；二是换一条 disc > 0 的曲线（比如 61a1 或 141a1）——如果 t = 1 的基线在 disc > 0 的曲线上都在 0.9 附近，那“disc 的符号”就是那条曲线层面的不变量，这一条比继续追 t 值钱得多。')

para('附录　脚本与数据：37a1 采集 _c87_1…4.gp（逐行 ellminimalmodel + ellglobalred + lfun，输出 d|c|tam|√Sha|残差），四段共 1486 行原始记录、1317 行 L ≠ 0，墙钟 57 / 187 / 307 / 445 秒。统计 _stat87.py、_stat87b.py。周期探针 _probe87.gp（非极小，作废）、_probe87b.gp（极小，正确）、_ver87.py（43a1 的 54 行逐行验证）。主数据 _c87_1…4.res，字段 d|c|tam|√Sha|残差对。', size=10.5)

doc.save(OUT)
print('saved', OUT, 'paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('37: %.4f/%d %.4f/%d d=%+.4f z=%.2f' % (a37, na37, b37, nb37, d37, z37))
print('MH37 OR=%.3f z=%.2f' % (OR37, zMH37))
print('tam1: 37 %d/%d  43 %d/%d' % (sum(1 for r in tam1_37 if r['sha'] % 2), len(tam1_37),
                                     sum(1 for r in tam1_43 if r['sha'] % 2), len(tam1_43)))