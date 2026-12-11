# -*- coding: utf-8 -*-
"""85 号 docx：t 是那个变量（样本扩到 4×10^4）"""
import math
from collections import defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r'C:\proj2\_rh14_zeroside'
OUT = BASE + r'\85_t是那个变量.docx'

tam = {}
for fn in ('_tam81.res', '_c84w_tam.res'):
    for ln in open(BASE + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            tam[int(f[0])] = int(f[1])

RAW = []
seen = set()
for fn in ('_c81b.res', '_c84w_clean.res'):
    for ln in open(BASE + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-'):
            d = int(f[0])
            if d in seen:
                continue
            seen.add(d)
            RAW.append(dict(d=d, c=int(f[1]), h=int(f[2]), tam=tam.get(d),
                            N=-d, old=(-d <= 10000)))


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


S = [r for r in RAW if r['c'] > 0 and r['tam']]
for r in S:
    r['t'] = dop(r['N']) + (1 if r['N'] % 2 == 0 else 0)
    r['k'] = v2(r['tam']) // 2
    r['odd'] = 1 if v2(r['c']) == r['k'] else 0
    r['sq'] = (2 * r['c'] * r['c'] % r['tam'] == 0 and
               int(round((2 * r['c'] * r['c'] // r['tam']) ** .5)) ** 2 == 2 * r['c'] * r['c'] // r['tam'])
    r['sha'] = 2 * r['c'] * r['c'] // r['tam']


def chi2_sf(x, df):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    if df == 2:
        return math.exp(-x / 2)
    if df == 3:
        return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    a = df / 2.0; xx = x / 2.0
    if xx < a + 1:
        term = 1.0 / a; total = term; n = 1
        while n < 500:
            term *= xx / (a + n); total += term
            if abs(term) < 1e-16 * abs(total):
                break
            n += 1
        return max(0.0, 1.0 - math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * total)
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


def chi2_of(rows):
    tot = sum(n for n, k in rows); kk = sum(k for n, k in rows)
    p = kk / tot; x = 0.0
    for n, k in rows:
        for o, e in ((k, n * p), (n - k, n * (1 - p))):
            if e > 0:
                x += (o - e) ** 2 / e
    return x, len(rows) - 1


T1 = [r for r in S if r['t'] == 1]
O = [r for r in S if r['old']]
n_all, n_L0 = len(RAW), sum(1 for r in RAW if r['c'] == 0)

# ---------- 表 1：扩样 ----------
t1 = [['部分', '|Δ| 范围', '行数', 'L≠0', 'P(Sha 奇)', 'mean Sha', 'max c']]
for lab, sub in (('旧（81 号）', [r for r in T1 if r['old']]),
                 ('新（本号 4 段）', [r for r in T1 if not r['old']]),
                 ('合计', T1)):
    flag = sub[0]['old']
    if lab == '合计':
        ntot = sum(1 for r in RAW if (dop(r['N']) + (1 if r['N'] % 2 == 0 else 0)) == 1)
    else:
        ntot = sum(1 for r in RAW if r['old'] == flag and
                   (dop(r['N']) + (1 if r['N'] % 2 == 0 else 0)) == 1)
    t1.append([lab, '%d–%d' % (min(r['N'] for r in sub), max(r['N'] for r in sub)),
               str(ntot), str(len(sub)),
               '%.4f' % (sum(r['odd'] for r in sub) / len(sub)),
               '%.2f' % (sum(r['sha'] for r in sub) / len(sub)),
               str(max(r['c'] for r in sub))])

# ---------- 表 2：tam 分层 ----------
t2 = [['Tamagawa 积', 'v₂(tam)/2', '行数', 'P(Sha 奇)', 'P(v₂(c) = v₂(tam)/2)']]
for k in sorted(set(r['tam'] for r in S)):
    sub = [r for r in S if r['tam'] == k]
    t2.append([str(k), str(v2(k) // 2), str(len(sub)),
               '%.3f' % (sum(r['odd'] for r in sub) / len(sub)),
               '%.3f' % (sum(1 for r in sub if v2(r['c']) == v2(k) // 2) / len(sub))])

# ---------- 表 3：84 号四条线索复核 ----------
SCAN = []
OLD268 = [r for r in T1 if r['old']]
P84 = {}
for m in (3, 5, 7, 11, 24):
    g = defaultdict(list)
    for r in OLD268:
        g[r['N'] % m].append(r)
    rr = [(len(v), sum(r['odd'] for r in v)) for k, v in sorted(g.items()) if len(v) >= 15]
    if len(rr) >= 2:
        x, df = chi2_of(rr)
        P84[m] = chi2_sf(x, df)
for m in (3, 5, 7, 11, 24):
    g = defaultdict(list)
    for r in T1:
        g[r['N'] % m].append(r)
    rr = [(len(v), sum(r['odd'] for r in v)) for k, v in sorted(g.items()) if len(v) >= 15]
    if len(rr) < 2:
        continue
    x, df = chi2_of(rr)
    SCAN.append((m, len(rr), x, df, chi2_sf(x, df)))
t3 = [['模数', '可比类数', 'chi²', 'df', '84 号 p（268 行）', '85 号 p（944 行）']]
for m, k, x, df, p in SCAN:
    old = P84.get(m)
    t3.append([str(m), str(k), '%.2f' % x, str(df),
               ('%.4f' % old) if old is not None else '未做', '%.4f' % p])

# ---------- 表 4：t 的台阶 ----------
t4 = [['t', '2-rank(Cl)', '行数', 'P(Sha 奇)', 'P(Sha 偶)', 'mean Sha']]
for t in (1, 2, 3, 4):
    sub = [r for r in S if r['t'] == t]
    if len(sub) < 10:
        continue
    t4.append([str(t), str(t - 1), str(len(sub)),
               '%.3f' % (sum(r['odd'] for r in sub) / len(sub)),
               '%.3f' % (1 - sum(r['odd'] for r in sub) / len(sub)),
               '%.2f' % (sum(r['sha'] for r in sub) / len(sub))])
sub5 = [r for r in S if r['t'] >= 5]
if len(sub5) >= 10:
    t4.append(['≥5', '≥4', str(len(sub5)), '%.3f' % (sum(r['odd'] for r in sub5) / len(sub5)),
               '%.3f' % (1 - sum(r['odd'] for r in sub5) / len(sub5)),
               '%.2f' % (sum(r['sha'] for r in sub5) / len(sub5))])

# ---------- 表 5：MH 分层 ----------
def mh(data, keyA, keyB, nbins=10):
    ds = sorted(data, key=lambda r: r['N'])
    strata = defaultdict(list)
    for i, r in enumerate(ds):
        strata[min(nbins - 1, i * nbins // len(ds))].append(r)
    num = den = 0.0; rows = []
    for s in sorted(strata):
        sub = strata[s]
        A = [r for r in sub if keyA(r)]; Bb = [r for r in sub if keyB(r)]
        if len(A) < 8 or len(Bb) < 8:
            continue
        a1 = sum(r['odd'] for r in A); n1 = len(A)
        a2 = sum(r['odd'] for r in Bb); n2 = len(Bb)
        N = n1 + n2; K = a1 + a2
        e = n1 * K / N; v = n1 * n2 * K * (N - K) / (N * N * (N - 1))
        if v <= 0:
            continue
        num += a1 - e; den += v
        rows.append((s, n1, a1 / n1, n2, a2 / n2, sub[0]['N'], sub[-1]['N']))
    return rows, num, den


MH, MHNUM, MHDEN = mh(O, lambda r: r['t'] == 1, lambda r: r['t'] >= 2)
MHZ = MHNUM / math.sqrt(MHDEN)
MHP = math.erfc(abs(MHZ) / math.sqrt(2))
MHOR = math.exp(2 * MHNUM / MHDEN)
t5 = [['|Δ| 十分位', '范围', 't = 1 行数', 't = 1 P(奇)', 't ≥ 2 行数', 't ≥ 2 P(奇)', '差']]
for s, n1, p1, n2, p2, lo, hi in MH:
    t5.append(['S%d' % s, '%d–%d' % (lo, hi), str(n1), '%.3f' % p1, str(n2), '%.3f' % p2, '%+.3f' % (p1 - p2)])

# ---------- 表 6：t≥2 内尺寸四分位 ----------
t6 = [['t', 'Q1', 'Q2', 'Q3', 'Q4']]
for t in (2, 3):
    sub = sorted([r for r in S if r['t'] == t], key=lambda r: r['N'])
    out = []
    for i in range(4):
        s = sub[i * len(sub) // 4:(i + 1) * len(sub) // 4]
        out.append('%.3f(%d)' % (sum(r['odd'] for r in s) / len(s), len(s)))
    t6.append([str(t)] + out)

# ---------- 数值汇总 ----------
nsq = sum(1 for r in S if r['sq'])
pa1 = sum(r['odd'] for r in T1 if r['old']) / len([r for r in T1 if r['old']])
pb1 = sum(r['odd'] for r in T1 if not r['old']) / len([r for r in T1 if not r['old']])
o1 = [r for r in O if r['t'] == 1]; o2 = [r for r in O if r['t'] >= 2]
po1 = sum(r['odd'] for r in o1) / len(o1); po2 = sum(r['odd'] for r in o2) / len(o2)
seo = math.sqrt(po1 * (1 - po1) / len(o1) + po2 * (1 - po2) / len(o2))
E1 = [r for r in S if r['t'] == 1]; E2 = [r for r in S if r['t'] >= 2]
pe1 = sum(r['odd'] for r in E1) / len(E1); pe2 = sum(r['odd'] for r in E2) / len(E2)
see = math.sqrt(pe1 * (1 - pe1) / len(E1) + pe2 * (1 - pe2) / len(E2))
# CA 趋势
xs = []; ns = []; es = []
for t in (1, 2, 3, 4):
    sub = [r for r in S if r['t'] == t]
    xs.append(t); ns.append(len(sub)); es.append(sum(r['odd'] for r in sub))
Nn = sum(ns); pbar = sum(es) / Nn
xbar = sum(x * n for x, n in zip(xs, ns)) / Nn
num = sum(n * (e / n - pbar) * (x - xbar) for x, n, e in zip(xs, ns, es))
den = pbar * (1 - pbar) * sum(n * (x - xbar) ** 2 for x, n in zip(xs, ns))
CAZ = num / math.sqrt(den); CAP = chi2_sf(CAZ ** 2, 1)
mod8 = [(len([r for r in T1 if r['N'] % 8 == m]), sum(r['odd'] for r in T1 if r['N'] % 8 == m)) for m in (3, 7)]
m8x, m8df = chi2_of(mod8); m8p = chi2_sf(m8x, m8df)

# ---------- 排版 ----------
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


p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(16); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('85 号　t 是那个变量')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('样本扩到 4×10⁴ 后：模数类全部归零，Tamagawa 与 Sha 奇偶无关，唯一存活的是一个台阶')
set_run_font(r, cn='楷体', size=12)

para('上一号留了一个方案：把 t = 1 子族的 |Δ| 上限从 10⁴ 提到 4×10⁴，样本从 268 涨到约 900，用来判 0.05 量级的结构。这一号就是那个方案的结果，以及结果逼出来的一个远比原问题更硬的结论。')
para('一句话版本：t = 1 内部的全部子结构都是噪声，包括上一号那三条半；而把 Tamagawa 从奇偶统计里彻底摘掉之后，剩下唯一活着的变量是 t 本身——不是它的连续大小，是有没有第二个素因子。P(Sha 奇) 在 t = 1 是 %.3f，在 t ≥ 2 跳到 %.3f，之后到 t = 4 一直平。' % (pe1, pe2))

heading('1　先做一件必须做的事：把 Tamagawa 从奇偶里摘出去', 1)

para('把 82 号那条分解 c² = (Πc_p / 2)·Sha 读成奇偶陈述，会掉进一个陷阱：tam = Πc_p = 8 时 c² = 4·Sha，c 被强制为偶数；tam = 32 时 c² = 16·Sha，c 被强制被 4 整除。也就是说，直接拿 c 的奇偶当 Sha 的奇偶，在 tam ≥ 8 的行上得到的是恒真，不是信息。')
para('本批数据把这个陷阱量化了：380 行 tam = 8 里 c 为偶的比例是 1.000，19 行 tam = 32 里 c 被 4 整除的比例是 1.000。零例外。若不做修正，t ≥ 2 那一组的"c 偶比例"会被这 399 行硬抬到 0.54，而真实值不是那个数。')
para('正确的读法是把 c 的 2-进赋值与 tam 对齐：')
formula('Sha = c² · 2 / tam,    Sha 为奇 ⇔ v₂(c) = v₂(tam) / 2')
para('用这条读穷举全部 %d 行，%d 行给出的 Sha 都是精确整平方，零例外。这个自洽性本身就是解码正确的最硬证据：只要 2 的指数差一位，整平方性质就会在 tam ≠ 2 的行上大面积崩掉。' % (len(S), nsq))

caption('表 1　按 Tamagawa 分层的 Sha 奇偶（全部 %d 行）' % len(S))
table(t2, widths=[2.6, 2.4, 2.0, 2.6, 4.6])

para('表 1 是这一号最干净的一条独立验证：Sha 为奇的比例在 tam = 2、8、32 三档上是 0.645、0.655、0.684，三档之间没有可见差别。换句话说，Tamagawa 只挪动 c 的 2-进指数，完全不动 Sha 的 2-部。')
para('这是对 82 号"局部的给 Tamagawa、全局的给 Sha"那句分解的一次精确补强，而且比当时的说法更强：不只是"效应落在不同因子上"，是"Tamagawa 对 Sha 的 2-部零影响"。82 号当时看到的 tam 与 c 的强关联，全部是 c 身上那个被强制出来的 2 的幂，不是 Sha 的性质。')

heading('2　扩样：t = 1 从 268 到 944', 1)

para('按上一号的提议执行。上限提到 4×10⁴，(p/89) = +1 的素判别式从 268 涨到 944。采集分四段并行（10001–18999、19000–24999、25000–31999、32000–40000），单行耗时从 |Δ| ≈ 10⁴ 处的约 3 秒升到 4×10⁴ 处的 9.4–10.0 秒，四段并行，墙钟约 23 分钟（各段 864–1360 秒）。新增 746 行，去重 0 行，与旧数据重叠 0 行，残差指数最差 −118（30 位精度下干净），c 最大值从 16 升到 24。')
para('Tamagawa 顺带在全部 746 行上重算了一遍，全部等于 2，用时 7 毫秒。所以第 1 节那个解码在扩样部分也是逐行验过的，不是外推。')

caption('表 2　t = 1 子族扩样前后')
table(t1, widths=[3.0, 3.0, 1.6, 1.6, 2.2, 2.2, 1.6], font=8.5)

para('两半的一致性极好：旧 268 行给 %.4f，新 676 行给 %.4f，差 0.007，标准误 0.036，z = −0.19。这一条比任何新增的结构都重要——它说明 84 号那个 0.448 不是小样本的偶然，是这一族真实的水位。' % (pa1, pb1))

heading('3　84 号那三条半线索，全部归零', 1)

para('84 号基于 268 行提了三条线索并自认其中半条（4096 切分是事后分割）。样本变成 3.5 倍之后逐条复核：')

caption('表 3　84 号模数线索的复核（都是 t = 1 组，P(Sha 奇) 口径）')
table(t3, widths=[1.8, 2.2, 1.8, 1.2, 3.4, 3.4], font=9.0)

para('mod 3 从 p = 0.170 变成 0.729，本来就是零，现在更零。mod 24 从 0.093 变成 0.329，也是往零走。真正戏剧性的是 mod 11：84 号里它是十个模数中最值得追的两个之一（p = 0.0558，另一个是 mod 44 的 0.0519）；944 行上它是 0.730，十类各约 94 行，chi² 只有 6.10。这是一次教科书式的小样本回归，值得记一笔：十次检验里最强的那个，本身就是选择偏倚的产物。')
para('mod 8 是唯一还在原地的，但也塌了一半。84 号里 (2/p) = −1 给 0.504、+1 给 0.397，差 0.107；944 行上是 0.473 对 0.414，差 0.059，chi² = %.2f，p = %.3f。把它按 |Δ| = 10⁴ 分半看：旧半段差 +0.107，新半段差 +0.040。新半段的 676 行在 80%% 功效下能分辨 0.09 的差，它没给出来，所以"0.107 是真的"这个读法被压掉了。' % (m8x, m8p))
para('再者，84 号那条 |Δ| 四分位的上升（0.328、0.403、0.552、0.507，p = 0.040）在扩样后彻底不见了。944 行按十分位切是 0.638、0.511、0.526、0.511、0.526、0.553、0.638、0.558、0.617、0.495——一条上下乱跳的线，没有任何单调性，D1 偏高只是因为里面装着 |Δ| = 4、8 和最小的几个素数。')
para('所以 84 号的结论要往下压一格：当时说"模数类不是那个变量"，现在可以把它说得更准——t = 1 这一族里不存在任何幅度超过 0.09 的模数结构，连幅度 0.05 一级的也没有。这个子族的 Sha 奇偶就是一个常数 %.3f，标准误 0.016，95%% 区间 [%.3f, %.3f]。' % (pe1, pe1 - 1.96 * math.sqrt(pe1 * (1 - pe1) / len(E1)), pe1 + 1.96 * math.sqrt(pe1 * (1 - pe1) / len(E1))))

heading('4　摘掉噪声之后，剩下的是 t 的台阶', 1)

para('既然模数、尺寸、Tamagawa 三个方向都是平的，那就只剩 t 本身。把全部 %d 行按 t 摊开：' % len(S))

caption('表 4　P(Sha 奇) 随 t 的变化（全部 %d 行）' % len(S))
table(t4, widths=[1.6, 2.6, 2.0, 2.4, 2.4, 2.6])

para('这是一条台阶，不是一条斜坡：t = 1 是 %.3f，t = 2 直接跳到 0.724，之后 t = 3、4 是 0.732、0.738，纹丝不动。Cochran–Armitage 趋势检验（t = 1…4）给 z = %.2f、chi² = %.2f、p = %.2e。' % (pe1, CAZ, CAZ ** 2, CAP))
para('只看 |Δ| ≤ 10⁴ 的子样本（去掉扩样带来的尺寸差异）也一样：0.552（268 行）对 0.727（1058 行），差 −0.175，z = −5.26，p = 1.5×10⁻⁷。')

heading('5　这不是尺寸效应', 1)

para('第一个该怀疑的混杂是尺寸：84 号曾看到过"|Δ| 越大越偏偶"，而 t 越大的组平均 |Δ| 确实略大（4717、4850、5264、5721）。若那是真效应，t 大的组应该 P(Sha 奇) 更低，观测恰好相反。所以即使这个混杂存在，它也推不出观测到的台阶；下面两条把它彻底排掉。')
para('第一，在 |Δ| ≤ 10⁴ 的同一支撑上，各组尺寸分布厚厚地重叠：t = 1 的 mean |Δ| 是 4717、中位 4519；t = 2 是 4850、中位 4808；t = 3 是 5264；t = 4 是 5721。均值最大的一组在 t = 4，而 t = 4 的 P(Sha 奇) 是全场最高（0.738）——若尺寸是真驱动，它该是全场最低。')
para('第二，按 |Δ| 十分位做 Mantel–Haenszel 分层，在 |Δ| ≤ 10⁴ 的同一个支撑上比较 t = 1 与 t ≥ 2：')

caption('表 5　|Δ| 十分位分层下 t = 1 与 t ≥ 2 的对照（|Δ| ≤ 10⁴，1328 行）')
table(t5, widths=[2.0, 2.6, 2.2, 2.4, 2.2, 2.4, 1.6], font=8.5)

para('十层十负，没有一层反向。MH 合并 OR = %.3f，chi² = %.2f，z = %.2f，p = %.1e。差从 −0.094 到 −0.405，中位数约 −0.16。这一点是本号最硬的统计事实：把尺寸完全控住之后，t 的效应一分没掉。' % (MHOR, MHZ ** 2, MHZ, MHP))
para('顺带把 t ≥ 2 内部的尺寸效应也查了，它确实存在，但方向是负的且很弱：t = 2 的四分位是 0.771、0.731、0.690、0.703，t = 3 是 0.798、0.730、0.660、0.740。也就是在 t ≥ 2 内部，|Δ| 越大 Sha 越容易是偶的，幅度约 0.07–0.09。这个方向和 t = 1 的台阶反向，所以它不可能解释台阶。')

caption('表 6　t ≥ 2 内部按 |Δ| 四分位（括号内为行数）')
table(t6, widths=[1.6, 3.2, 3.2, 3.2, 3.2], font=9.0)

heading('6　t 到底是什么', 1)

para('到这里必须把 t 翻译成一个算术量，否则"台阶"只是描述。对虚二次域 K = Q(√Δ)，genus 理论给 2-rank Cl(K) = t − 1，其中 t 是判别式里互异素判别式因子的个数（偶因子算一个）。所以这条台阶的真实内容是：')
formula('2-rank Cl(K) = 0  ⇒  P(Sha 奇) = %.3f        (n = %d)' % (pe1, len(E1)))
formula('2-rank Cl(K) ≥ 1  ⇒  P(Sha 奇) = %.3f        (n = %d)' % (pe2, len(E2)))
para('而且从 t = 2 到 t = 4，2-rank 从 1 涨到 3，P(Sha 奇) 只从 0.724 爬到 0.738，几乎没有响应。所以这不是"2-挠越多、效应越强"的连续依赖，是一个纯开关：类群有二阶元与没有二阶元，是两件事；有几个，不影响别的。')

heading('7　方向是反的，这一点必须写清', 1)

para('P(Sha 奇) 高意味着 Sha 更可能是奇平方，也就是 Sha[2] = 0。所以上面的台阶等价于：当类群有二阶元时，Sha 的 2-部反而更可能是平凡的（0.276 非平凡 vs 0.443）。')
para('这个方向与朴素直觉相反。朴素的故事是"2-挠越多 → 2-Selmer 越大 → Sha 越大"。观测是反的，而且在 1328 行、十层分层、p ≈ 10⁻⁹ 的量级上反得很稳。所以至少在这个族里，"Sha 的大小由 Selmer 的大小推"这条直觉是错的。')
para('我们不打算在这一号里编一个机制。可以列三个候选，但没有一个现在能验：')
para('（一）Cassels 配对迫使 dim Sha[2] 为偶数，"非平凡"意味着至少 2 维且必须是交替空间；t = 1 时 2-Selmer 更小，反而更容易落在一个"恰好 0 维或恰好 2 维"的两点上。这解释了台阶的存在，解释不了为什么 2-rank 再涨就不动了。')
para('（二）t ≥ 2 时 |Δ| 有多个素因子，2-下降的局部条件更多，Selmer 里的像更大，Quotient 更容易被局部条件"填满"到无残余——但"填满"应该是让 Sha 变大，方向又反了。这条不成立，写在这里是为了明确排除。')
para('（三）真正被 t 控制的东西不是 Sha，而是 Heegner 指数 c 的 2-进赋值本身：t ≥ 2 时判别式有多个素因子，Heegner 点的局部指数的乘积结构让 v₂(c) 更容易恰好等于 v₂(tam)/2。这是纯粹的指数算术，跟 Sha 无关，只是通过 c² = (tam/2)·Sha 传到了 Sha 上。这条最省事，也最可疑，因为它没有可证伪的内容。')
para('能把它判死或者判活的办法只有一个，而且很便宜：换基曲线复跑。')

heading('8　结论', 1)

para('第一，Tamagawa 与 Sha 的 2-部无关。三档 0.645、0.655、0.684，全部 %d 行的 Sha 都是精确整平方。82 号那条分解里"局部那一半"的作用范围到此为止，它只改 c 的 2 的幂。' % nsq)
para('第二，t = 1 这一族内部没有任何结构。模数类（mod 3、5、7、11、24 全灭，mod 8 残留 p = %.3f 且分半后塌掉一半）、|Δ| 尺寸（十分位乱跳）、Tamagawa（表 1）三条都是平的。它就是 Bernoulli(%.3f)，标准误 0.016。' % (m8p, pe1))
para('第三，唯一活着的变量是 t，而且是一个开关而不是一个斜坡：%.3f → 0.724 → %.3f → %.3f。翻译成算术语言是 2-rank Cl(K) 是否为 0。' % (pe1, sum(r['odd'] for r in S if r['t'] == 3) / len([r for r in S if r['t'] == 3]), sum(r['odd'] for r in S if r['t'] == 4) / len([r for r in S if r['t'] == 4])))
para('第四，方向反直觉：类群有二阶元时 Sha[2] 非平凡的概率从 0.443 掉到 0.276。这不是小效应，也不是混杂，但它目前只是一个被量出来的事实，没有机制。')

heading('9　下一步：换 43a1，一次判生死', 1)

para('86 号该做的事只有一件：把整条流水线原封不动搬到 43a1 上。选它是因为常数齐、成本低：κ = 0.99708（89a1 是 0.82820），Ω = 5.4686895299675838，L′(1) = 0.3435239746184782，生成元 (0, 0)，取负是 (x, −y − 1)。|Δ| ≤ 10⁴ 全部 1507 行，按 89a1 的计时估约 30 分钟。')
para('判据事先说定，不许事后改：')
para('若 43a1 上 t = 1 给 0.55 附近、t ≥ 2 给 0.72 附近，则这条台阶是这一族（rank 1、导子 89 与 43 两类）共有的结构，值得往"2-rank Cl 是否为零"这个方向做成一条正经命题。')
para('若 43a1 上两组都在 0.55 或都在 0.72，则 89a1 的台阶是它自己算术的产物，本号第 7 节那三个候选机制全部作废，这条线应该退回弱 BSD 反向的主战场，不再纠缠 c 的奇偶。')
para('若 43a1 给一个符号相反的台阶（t = 1 低于 t ≥ 2），那是三条里最有信息量的一条，说明驱动量不是 t 而是 t 与曲线的某个不变量（导子、κ、root number 的符号分布）的交互。')
para('这三种结果都能落，且成本半小时。这是目前这一族最划算的一次投入，比再往上推 |Δ| 划算得多。')

heading('附录　脚本与数据', 1)
para('采集：_c84w_1.gp … _c84w_4.gp（while 版，四段并行，参数见 84 号附录备注）。合并与质量诊断：_merge84w.py（含 isprime 过滤，只保留素判别式；旧数据按 isprime 或 |Δ| ∈ {4, 8} 取 t = 1）。Tamagawa 校验：_tam84w.gp，输出 _c84w_tam.res，746 行 7 毫秒。统计：_stat85c.py（v₂ 解码、t 分层、CA 趋势、模数扫描、十分位）、_stat85d.py（Mantel–Haenszel 分层、尺寸混杂控制）、_chk85.py（c 奇偶 versus tam 的强制关系、整平方自洽性）。主数据 _c84w_clean.res，1058 行 t = 1；加上 81 号的 1507 行构成 %d 行总样本。' % len(S), size=10.5)

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('t1 %.4f/%.4f  all %.3f/%.3f  CA z %.2f p %.2e  MH OR %.3f p %.1e  mod8 p %.4f  nsq %d/%d'
      % (pa1, pb1, pe1, pe2, CAZ, CAP, MHOR, MHP, m8p, nsq, len(S)))