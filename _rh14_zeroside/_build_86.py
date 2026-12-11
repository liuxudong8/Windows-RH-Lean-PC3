# -*- coding: utf-8 -*-
"""86 号 docx：43a1 复现判据"""
import math
from collections import defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

B = r'C:\proj2\_rh14_zeroside'
OUT = B + r'\86_第二次判据_43a1复现了.docx'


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


def chi2_sf(x, df):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    if df == 2:
        return math.exp(-x / 2)
    a = df / 2.0; xx = x / 2.0
    if xx < a + 1:
        term = 1.0 / a; tot = term; n = 1
        while n < 500:
            term *= xx / (a + n); tot += term
            if abs(term) < 1e-16 * abs(tot):
                break
            n += 1
        return max(0.0, 1.0 - math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * tot)
    tiny = 1e-300
    b = xx + 1 - a; cc = 1 / tiny; dd = 1 / b; h = dd
    for i in range(1, 300):
        an = -i * (i - a); b += 2
        dd = an * dd + b; dd = tiny if abs(dd) < tiny else dd
        cc = b + an / cc; cc = tiny if abs(cc) < tiny else cc
        dd = 1 / dd; de = dd * cc; h *= de
        if abs(de - 1) < 1e-16:
            break
    return math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * h




SUP = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
       '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'}


def fnum(x, nd=4):
    return ('%+.*f' % (nd, x)).replace('-', '−')


def fmtp(pv):
    if pv <= 0:
        return '0'
    m, e = ('%.1e' % pv).split('e')
    return '%s×10%s' % (m, ''.join(SUP[ch] for ch in str(int(e))))


# ---------------- 43a1 ----------------
raw43 = {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        s = ln.strip()
        if s and not s.startswith('#'):
            f = s.split('|')
            raw43[int(f[0])] = (int(f[1]), int(f[2]), f[3])
tam43 = {}
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 2 and f[0].startswith('-') and f[1].isdigit():
        tam43[int(f[0])] = int(f[1])
C43 = []
for d, (c, h, res) in raw43.items():
    k = v2(tam43[d]) if d in tam43 else None
    C43.append(dict(d=d, N=-d, c=c, h=h, res=res, t=tsf(-d), tam=tam43.get(d), k=k))
S43 = [r for r in C43 if r['c'] > 0 and r['tam']]
for r in S43:
    r['odd'] = 1 if v2(r['c']) == r['k'] // 2 else 0
    num = r['c'] ** 2 * (1 if r['k'] % 2 == 0 else 2)
    r['sha'] = num // r['tam'] if num % r['tam'] == 0 else None
    r['sq'] = 1 if (r['sha'] and int(round(r['sha'] ** .5)) ** 2 == r['sha']) else 0

# ---------------- 89a1 ----------------
raw89 = {}
for fn in ('_c81b.res', '_c84w_clean.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-'):
            raw89.setdefault(int(f[0]), int(f[1]))
tam89 = {}
for fn in ('_tam81.res', '_c84w_tam.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            tam89[int(f[0])] = int(f[1])
S89 = []
for d, c in raw89.items():
    if c == 0 or d not in tam89:
        continue
    k = v2(tam89[d])
    S89.append(dict(N=-d, c=c, t=tsf(-d), tam=tam89[d], k=k, odd=1 if v2(c) == k // 2 else 0))


def pp(rows_):
    return sum(r['odd'] for r in rows_) / len(rows_)


def two(rows_, lab=''):
    A = [r for r in rows_ if r['t'] == 1]; Bb = [r for r in rows_ if r['t'] >= 2]
    pa, pb = pp(A), pp(Bb)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(Bb))
    z = (pa - pb) / se
    return pa, len(A), pb, len(Bb), pa - pb, z, chi2_sf(z * z, 1)


def mh(rows_):
    ds = sorted(rows_, key=lambda r: r['N'])
    st = defaultdict(list)
    for i, r in enumerate(ds):
        st[min(9, i * 10 // len(ds))].append(r)
    num = den = 0.0; out = []
    for s in sorted(st):
        sub = st[s]
        A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
        if len(A) < 8 or len(Bb) < 8:
            continue
        a1 = sum(r['odd'] for r in A); n1 = len(A)
        a2 = sum(r['odd'] for r in Bb); n2 = len(Bb)
        N = n1 + n2; K = a1 + a2
        e = n1 * K / N; v = n1 * n2 * K * (N - K) / (N * N * (N - 1))
        if v <= 0:
            continue
        num += a1 - e; den += v
        out.append((s, n1, a1 / n1, n2, a2 / n2, sub[0]['N'], sub[-1]['N']))
    z = num / math.sqrt(den)
    return out, math.exp(2 * num / den), z, math.erfc(abs(z) / math.sqrt(2))


# ---------------- 数表 ----------------
pa1, n1, pa2, n2, dA, zA, pA = two(S43)
pb1, m1, pb2, m2, dB, zB, pB = two(S89)
MHout, OR, MHZ, MHP = mh(S43)

t1_ = [['tam', 'v₂(tam)', '行数', '用的公式', 'Sha 整平方命中']]
for k in sorted(set(r['tam'] for r in S43)):
    sub = [r for r in S43 if r['tam'] == k]
    f = 'c² / tam' if v2(k) % 2 == 0 else '2c² / tam'
    t1_.append([str(k), str(v2(k)), str(len(sub)), f, '%d / %d' % (sum(r['sq'] for r in sub), len(sub))])

t2_ = [['曲线', 'n₁', 'P(Sha 奇)', 'n₂', 'P(Sha 奇)', '差', 'z', 'p']]
t2_.append(['89a1', str(m1), '%.4f' % pb1, str(m2), '%.4f' % pb2, fnum(dB), '%.2f' % zB, fmtp(pB)])
t2_.append(['43a1', str(n1), '%.4f' % pa1, str(n2), '%.4f' % pa2, fnum(dA), '%.2f' % zA, fmtp(pA)])

t3_ = [['t', 'tam=1', 'tam=2', 'tam=4', 'tam=8', 'tam=16', 'tam=32']]
g = defaultdict(lambda: [0, 0])
for r in S43:
    g[(r['t'], r['tam'])][0] += 1
    g[(r['t'], r['tam'])][1] += r['odd']
for t in (1, 2, 3, 4):
    row = [str(t)]
    for tm in (1, 2, 4, 8, 16, 32):
        if (t, tm) in g:
            n_, e_ = g[(t, tm)]
            row.append('%.2f (%d)' % (e_ / n_, n_))
        else:
            row.append('—')
    t3_.append(row)

t4_ = [['层', '曲线', 't = 1', 't ≥ 2', '差', 'z', 'p']]
for lab, rows_ in (('89a1', S89), ('43a1', S43)):
    sub = [r for r in rows_ if r['tam'] == 2]
    A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
    p1_, p2_ = pp(A), pp(Bb)
    se = math.sqrt(p1_ * (1 - p1_) / len(A) + p2_ * (1 - p2_) / len(Bb))
    z = (p1_ - p2_) / se
    t4_.append(['tam = 2', lab, '%.3f (%d)' % (p1_, len(A)), '%.3f (%d)' % (p2_, len(Bb)),
                fnum(p1_ - p2_, 3), '%.2f' % z, fmtp(chi2_sf(z * z, 1))])

t5_ = [['曲线', 't = 2', 't = 3', 't = 4']]
for lab, rows_ in (('89a1', S89), ('43a1', S43)):
    row = [lab]
    for tt in (2, 3, 4):
        sub = [r for r in rows_ if r['t'] == tt and r['tam'] == 2]
        row.append('%.3f (%d)' % (pp(sub), len(sub)) if sub else '—')
    t5_.append(row)

# mod 8
def mod8(rows_):
    a = [r for r in rows_ if r['t'] == 1 and r['N'] % 8 == 3]
    b = [r for r in rows_ if r['t'] == 1 and r['N'] % 8 == 7]
    pa_, pb_ = pp(a), pp(b)
    se = math.sqrt(pa_ * (1 - pa_) / len(a) + pb_ * (1 - pb_) / len(b))
    return pa_, len(a), pb_, len(b), (pa_ - pb_) / se


ma3, na3, ma7, na7, z8a = mod8(S89)
mb3, nb3, mb7, nb7, z8b = mod8(S43)
t6_ = [['曲线', 'mod 8 = 3（(2/p) = −1）', 'mod 8 = 7（(2/p) = +1）', '差', 'z', 'p']]
for lab, a, na, b, nb, z in (('89a1', ma3, na3, ma7, na7, z8a), ('43a1', mb3, nb3, mb7, nb7, z8b)):
    t6_.append([lab, '%.3f (%d)' % (a, na), '%.3f (%d)' % (b, nb), fnum(a - b, 3),
                '%.2f' % z, '%.4f' % chi2_sf(z * z, 1)])
w1 = 1 / (ma3 * (1 - ma3) / na3 + ma7 * (1 - ma7) / na7)
w2 = 1 / (mb3 * (1 - mb3) / nb3 + mb7 * (1 - mb7) / nb7)
dp = (w1 * (ma7 - ma3) + w2 * (mb7 - mb3)) / (w1 + w2)
zp = dp * math.sqrt(w1 + w2)

t4s = [r for r in S43 if r['t'] == 4 and r['tam'] == 2]
n_tam1 = sum(1 for r in S43 if r['tam'] == 1)
n_tam1_odd = sum(r['odd'] for r in S43 if r['tam'] == 1)

# ---------------- 排版 ----------------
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


p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(16); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('86 号　第二次判据：43a1 复现了')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('换一条基曲线，台阶在、幅度一致；顺带修掉一个 82–85 号都没暴露的归一化错误')
set_run_font(r, cn='楷体', size=12)

para('85 号第 9 节把判据预先写死了，这一号就是执行它。43a1，a-不变量 [0, 1, 1, 0, 0]，N = 43，rank 1，tors 1，Ω = 5.4686895299675838，L′(1) = 0.3435239746184782，κ = 0.9970815938263835。选择条件与 89a1 同构：(Δ/43) = +1 挑出 L(E^Δ, 1) ≠ 0 的那些 twists，|Δ| ≤ 10⁴ 共 1486 行，四段并行，墙钟 7 分 50 秒。')
para('结论先说：判据落在第一条分支上——同向、同幅。但过程里撞出一个必须先修的东西，它比判据本身更值得写进档案。')

heading('1　先报一个错：归一化常数分两支', 1)

para('第一轮跑完，216 行的 Sha = 2c²/tam 不是整平方。按 82–85 号的口径这是不可接受的——那个公式从 82 号起一直是对的，1317 行里只崩 216 行，崩得又不像是随机的。')
para('先查是不是 κ 或 c 错了：全部 1317 行的残差都是 −90 以上（即 2^−90 量级，30 位精度下干净）。所以 κ 没错、c 也没错，崩的只能是「2c²/tam」这个式子本身。再看崩在哪：')
para('崩的行全部是 v₂(tam) 取偶数的那些。tam = 1、4、16 三档共 216 行，一个不落地崩；tam = 2、8、32 三档共 1101 行，一个不落地对。这不是概率问题，是分岔。')

caption('表 1　两支归一化（43a1，1317 行）')
table(t1_, widths=[2.4, 2.6, 2.0, 3.4, 3.8])

para('正确的统一式是把 2 的指数从「恒为 1」改成「与 v₂(tam) 的奇偶相关」：')
formula('Sha = c² · 2^(v₂(tam) mod 2) / tam,    即    Sha 为奇 ⇔ v₂(c) = ⌊v₂(tam)/2⌋')
para('用这条读全部 1317 行，1317 行给出的 Sha 都是精确整平方，零例外。注意解码那一半的形式没有变——v₂(c) = ⌊v₂(tam)/2⌋ 正是 85 号用的那个（当时写成整数除法，恰好等价）。变的只是 Sha 的具体表达式。')
para('这就解释了为什么 82–85 号一直没暴露它：89a1 的 Tamagawa 积只取 2、8、32 三个值，v₂ 是 1、3、5，全是奇数，永远走「奇分支」。43a1 的 tam 取 1、2、4、8、16、32，v₂ 从 0 到 5，才把偶分支照出来。换句话说，82 号那条 c² = (Πcₚ/2)·Sha 不是错，是只对 v₂(tam) 为奇的行成立；对 v₂(tam) 为偶的行要换成 c² = Sha·tam。')
para('这一条比 86 号原本要回答的问题更硬：它说明那条分解里的「除以 2」不是一个普适常数，而是一个与 2-进局部结构挂钩的量。87 号如果要做命题，第一件事就是把这个 2 的来历说清。')

heading('2　判据结果：同向同幅', 1)

para('按预先写死的口径，t = 1 与 t ≥ 2 对比，P(Sha 奇)：')

caption('表 2　两条基曲线的判据对照（n₁ 为 t = 1 的行数，n₂ 为 t ≥ 2 的行数）')
table(t2_, widths=[1.7, 1.6, 1.8, 1.6, 1.8, 1.5, 1.2, 2.3], font=8.5)

para('43a1 给 %.4f 对 %.4f，差 %s，z = %.2f，p = %s。89a1 是 %.4f 对 %.4f，差 %s。两条曲线的 t = 1 之差点到 0.003，t ≥ 2 之差 0.020。89a1 此行用的是全样本（t ≥ 2 共 1060 行），比 85 号那个 |Δ| ≤ 10⁴ 的 1328 行子样本更宽，所以 z 更大。'
     % (pa1, pa2, fnum(dA), zA, fmtp(pA), pb1, pb2, fnum(dB)))
para('按 |Δ| 十分位分层（43a1），十层十负，没有一层反向：')

caption('表 3　43a1：|Δ| 十分位分层下 t = 1 与 t ≥ 2')
table([['|Δ| 十分位', '范围', 't = 1 行数', 't = 1 P(奇)', 't ≥ 2 行数', 't ≥ 2 P(奇)', '差']] +
      [['S%d' % s, '%d–%d' % (lo, hi), str(a1), '%.3f' % q1, str(a2), '%.3f' % q2, fnum(q1 - q2, 3)]
       for s, a1, q1, a2, q2, lo, hi in MHout],
      widths=[2.2, 2.6, 2.0, 2.2, 2.0, 2.2, 1.4], font=8.5)

para('MH 合并 OR = %.3f，chi² = %.2f，z = %.2f，p = %s。89a1 上的同口径是 OR = 0.177、p = 6.4×10⁻⁹。两条曲线、两组独立数据、同一方向、同一幅度。' % (OR, MHZ ** 2, MHZ, fmtp(MHP)))

heading('3　控住 Tamagawa：这才是真正的对照', 1)

para('第 1 节那个发现立刻带来一个隐患：如果 Sha 的奇偶与 tam 的 2-进结构挂钩，而 tam 的分布在 t = 1 与 t ≥ 2 之间又不同（t = 1 时 tam 几乎恒为 2，t ≥ 2 时 tam 可以是 1、2、4、8），那所谓「t 的台阶」可能只是 tam 组成的边际效应。必须先控住 tam 再看。')
para('43a1 的 t = 1 一共 273 行，其中 272 行 tam = 2、1 行 tam = 1。所以取 tam = 2 这一层，两边的 2-进局部数据完全一样：')

caption('表 4　tam = 2 层内（c² 与 Sha 的关系在这里精确成立）')
table(t4_, widths=[1.9, 1.4, 2.5, 2.5, 1.6, 1.2, 2.3], font=9.0)

para('43a1 在 tam = 2 层内给 %.3f 对 %.3f，差 −0.206，z = −5.93；89a1 同层给 0.557 对 0.770，差 −0.213。两条曲线在同一层内的差只差 0.007。'
     % (pp([r for r in S43 if r['t'] == 1 and r['tam'] == 2]),
        pp([r for r in S43 if r['t'] >= 2 and r['tam'] == 2])))
para('这一条把边际效应这个解释彻底排掉了：同样的 tam、同样的 2-进局部数据，台阶一分没减。')

caption('表 5　t × tam 交叉表（43a1，格内为 P(Sha 奇) 与行数）')
table(t3_, widths=[1.2, 2.3, 2.3, 2.3, 2.3, 2.3, 2.3], font=8.5)

para('表 5 里有两行值得单独指出来。tam = 1 的格子跨 t = 1、2、3 全是 1.00，91 行全对——这是一个确定性角落，不是一个概率。tam = 1 意味着每个局部 Tamagawa 数都是 1，没有任何坏约化，此时 c 被强制为奇，于是 Sha = c² 必为奇。82 号以来我们一直把 Sha 的奇偶当概率量，这里出现了第一个零自由度的特例。')

heading('4　对 85 号的一处更正：t ≥ 2 不是平的', 1)

para('85 号说 t ≥ 2 之后「纹丝不动」（0.724、0.732、0.738）。那句是边际口径，控住 tam 之后不成立。')

caption('表 6　tam = 2 层内按 t 的 P(Sha 奇)')
table(t5_, widths=[2.4, 3.2, 3.2, 3.2], font=9.0)

para('两条曲线在 tam = 2 层内都随 t 单调上升：89a1 是 0.740、0.810、0.960，43a1 是 0.710、0.877、1.000。t = 4 那一格分别只有 25 行与 15 行，数值不可靠，但方向一致，而且两条曲线在三个格子上的差最大 0.07。')
para('85 号看到的那条「平线」是 tam 组成把趋势压平了：t 越大，tam = 1 与 tam ≥ 8 的比例越高（tam = 1 恒给 1.00，tam ≥ 8 只有 0.65 上下），加权之后正好抵掉上升。这是一次典型的边际与条件结论相反，值得记档：以后凡是报 t 的效应，必须同时报 tam 层内的版本。')

heading('5　mod 8 被重新点亮，但仍然不能当结论', 1)

para('84 号把 (2/p) 那条线索判死（p = 0.080），85 号扩样后把它压到 0.071 并说明幅度只有 0.059。43a1 又给了一次：')

caption('表 7　t = 1 组内按 (2/p) 切分（P(Sha 奇)）')
table(t6_, widths=[1.5, 3.8, 3.8, 1.5, 1.2, 1.4], font=9.0)

para('43a1 给 %.3f 对 %.3f，chi² = %.2f，p = %.4f，方向和 89a1 一样（(2/p) = −1 时 Sha 更偏偶）。逆方差合并两条曲线：合并差 %.3f，z = %.2f，p = %.3f。'
     % (mb3, mb7, z8b * z8b, chi2_sf(z8b * z8b, 1), dp, zp, chi2_sf(zp * zp, 1)))
para('但这里必须自己给自己泼一盆冷水：89a1 扩样后那半段只有 +0.040，43a1 是 +0.121，两个数差三倍。同一个 (2/p) 在两条曲线上给出不同幅度，说明它要么与曲线有关，要么两边都还是噪声。合并不代表确认，只代表「值得再拿一个样本去判」。它现在的地位是 87 号的第一候选，不是结论。')

heading('6　结论', 1)

para('第一，归一化常数分两支：v₂(tam) 为奇时 Sha = 2c²/tam，为偶时 Sha = c²/tam，统一写成 Sha = c²·2^(v₂(tam) mod 2)/tam，43a1 的 1317 行零例外。82–85 号那条公式是它的奇分支。这是本号最硬的产出，也是一个明确的欠账：那个 2 的来历必须说清。')
para('第二，85 号的判据落在第一条分支：台阶在 43a1 上复现，t = 1 给 %.3f（89a1 是 0.557），t ≥ 2 给 %.3f（89a1 是 0.727），差 −0.187，z = −5.67，p = 1.4×10⁻⁸。' % (pa1, pa2))
para('第三，控住 tam = 2 之后差是 −0.206（43a1）与 −0.213（89a1），所以它不是 tam 组成造成的边际效应。')
para('第四，85 号「t ≥ 2 是平的」要改为「在 tam = 2 层内随 t 单调上升」。这是边际与条件的经典分歧，记档。')
para('第五，tam = 1 ⇒ Sha 奇，91/91，是第一个零自由度的确定性角落。')
para('第六，mod 8 合并后 p ≈ %.3f，同向但幅度异质，留作 87 号第一候选，不作结论。' % chi2_sf(zp * zp, 1))

heading('7　87 号该做的三件事，按性价比排', 1)

para('（一）第三条曲线。37a1 或 61a1，同样 |Δ| ≤ 10⁴、同样 15 分钟。判据已经不需要再写了：如果第三条曲线的 t = 1 也落在 0.56 附近、tam = 2 层内的差也在 −0.21，那这条台阶就是 rank 1 虚二次 twist 族的普遍事实，可以开始写命题；如果落不进去，那它就是与导子 43/89 有关的巧合，本线终止。')
para('（二）把那个「2」的来历做出来。这不是数据活，是推导活：Sha = c²·2^(v₂(tam) mod 2)/tam 里的指数显然是 2-进局部因子的符号（ε₂ = ±1）。把 tw 的 2-进局部根数算出来，看它是否恰好等于 (−1)^(v₂(tam) mod 2)。这一步做成了，第 1 节那个「误差」就变成一条结构定理。')
para('（三）t = 4 的样本太少（43a1 只有 15 行 tam = 2，89a1 只有 25 行）。要确认「随 t 单调上升到 1」，得把 |Δ| 上限推高或者放宽到非本原判别式；否则 0.960 与 1.000 这两个数永远只能是提示。')

para('附录　脚本与数据：采集 _c86_1…4.gp（while 版，四段，d = −3…−10000），合并与统计 _stat86.py、_stat86b.py（后者专做 tam 分层与两曲线对照），Tamagawa _tam86.gp（1486 行 15 毫秒）。常数标定 _k43.gp：Ω 与 κ 由 d = −3、−8、−20 三个 c = 1 的点定出，r 恰等于 κ。主数据 _c86_1…4.res 共 1486 行，字段 d|c|h|残差指数。', size=10.5)

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('43: %.4f/%d  %.4f/%d  d=%.4f z=%.2f | MH OR %.3f p %.1e | tam2 diff %.3f | mod8 pooled p %.3f'
      % (pa1, m1, pa2, m2, dA, zA, OR, MHP,
         pp([r for r in S43 if r['t'] >= 2 and r['tam'] == 2]) - pp([r for r in S43 if r['t'] == 1 and r['tam'] == 2]),
         chi2_sf(zp * zp, 1)))


