# -*- coding: utf-8 -*-
"""84 号 docx：t=1 组按 mod 8 / mod 3 切分"""
import math
from collections import Counter, defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\84_模数类不是那个变量.docx'

c = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 4 and f[0].startswith('-'):
        c[int(f[0])] = (int(f[1]), int(f[2]))
tam = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_tam81.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 3 and f[0].startswith('-'):
        tam[int(f[0])] = int(f[1])


def dop(n):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    k = 0; p = 3
    while p * p <= n:
        if n % p == 0:
            k += 1
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        k += 1
    return k


def v2(n):
    return (n & -n).bit_length() - 1


R = []
for d, (cc, h) in c.items():
    if cc == 0:
        continue
    N = -d
    t = (1 if N % 2 == 0 else 0) + dop(N)
    sh = 2 * cc * cc // tam[d]
    R.append(dict(N=N, c=cc, sha=sh, tam=tam[d], t=t, s2=v2(sh),
                  ev=1 if v2(sh) > 0 else 0))
S = [r for r in R if r['t'] == 1]
Ss = sorted(S, key=lambda r: r['N'])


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
        lower = math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * total
        return max(0.0, 1.0 - lower)
    tiny = 1e-300
    b = xx + 1 - a; cc_ = 1 / tiny; dd = 1 / b; h = dd
    for i in range(1, 300):
        an = -i * (i - a); b += 2
        dd = an * dd + b; dd = tiny if abs(dd) < tiny else dd
        cc_ = b + an / cc_; cc_ = tiny if abs(cc_) < tiny else cc_
        dd = 1 / dd; de = dd * cc_; h *= de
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


# 表 1：mod 8 / mod 3
t1 = [['模数', '类', '行数', 'P(Sha 偶)', 'mean Sha', 'chi²', 'df', 'p']]
for lab, mod in (('mod 8', 8), ('mod 3', 3)):
    g = defaultdict(list)
    for r in S:
        g[r['N'] % mod].append(r)
    rows = []
    first = True
    for k in sorted(g):
        s = g[k]
        if len(s) < 12:
            continue
        rows.append((len(s), sum(r['ev'] for r in s)))
    x, df = chi2_of(rows)
    for k in sorted(g):
        s = g[k]
        if len(s) < 12:
            continue
        t1.append([lab if first else '', '[%d]' % k, str(len(s)),
                   '%.3f' % (sum(r['ev'] for r in s) / len(s)),
                   '%.2f' % (sum(r['sha'] for r in s) / len(s)),
                   '%.2f' % x if first else '', str(df) if first else '',
                   '%.4f' % chi2_sf(x, df) if first else ''])
        first = False

# 表 2：上下半 × mod 8
t2 = [['|Δ| 区间', 'mod 8 类', '行数', 'P(Sha 偶)', 'mean Sha', 'chi²', 'p']]
for lo, hi in [(4, 4096), (4096, 10001)]:
    s0 = [r for r in S if lo <= r['N'] < hi]
    rows = []
    first = True
    for m in (3, 7):
        ss = [r for r in s0 if r['N'] % 8 == m]
        rows.append((len(ss), sum(r['ev'] for r in ss)))
    x, df = chi2_of(rows)
    for m in (3, 7):
        ss = [r for r in s0 if r['N'] % 8 == m]
        t2.append(['[%d, %d)' % (lo, hi) if first else '', str(m), str(len(ss)),
                   '%.3f' % (sum(r['ev'] for r in ss) / len(ss)),
                   '%.2f' % (sum(r['sha'] for r in ss) / len(ss)),
                   '%.2f' % x if first else '', '%.4f' % chi2_sf(x, 1) if first else ''])
        first = False

# 表 3：四分位
t3 = [['四分位', '|Δ| 范围', '行数', 'P(Sha 偶)', 'mean Sha']]
rows = []
for i in range(4):
    s = Ss[i * len(Ss) // 4:(i + 1) * len(Ss) // 4]
    t3.append(['Q%d' % (i + 1), '%d–%d' % (s[0]['N'], s[-1]['N']), str(len(s)),
               '%.3f' % (sum(r['ev'] for r in s) / len(s)),
               '%.2f' % (sum(r['sha'] for r in s) / len(s))])
    rows.append((len(s), sum(r['ev'] for r in s)))
QX, QDF = chi2_of(rows)
QP = chi2_sf(QX, QDF)

# 表 4：模数扫描
t4 = [['模数', '可比类数', 'chi²', 'df', 'p', 'chi²/df', 'p×10']]
SCAN = []
for m in (5, 7, 11, 13, 16, 20, 24, 28, 40, 44):
    g = defaultdict(list)
    for r in S:
        g[r['N'] % m].append(r)
    rr = [(len(v), sum(r['ev'] for r in v)) for k, v in sorted(g.items()) if len(v) >= 15]
    if len(rr) < 2:
        continue
    x, df = chi2_of(rr)
    p = chi2_sf(x, df)
    SCAN.append((m, len(rr), x, df, p))
for m, k, x, df, p in SCAN:
    t4.append([str(m), str(k), '%.2f' % x, str(df), '%.4f' % p,
               '%.2f' % (x / df), '%.2f' % (p * len(SCAN))])

# 表 5：带内对比
t5 = [['|Δ| 带', 't=1 行数', 't=1 P(偶)', 't=1 meanSha',
       't≥2 行数', 't≥2 P(偶)', 't≥2 meanSha', '差']]
BANDS = [(4, 512), (512, 1024), (1024, 2048), (2048, 4096),
         (4096, 6144), (6144, 8192), (8192, 10001)]
npos = 0
for lo, hi in BANDS:
    a = [r for r in R if lo <= r['N'] < hi and r['t'] == 1]
    b = [r for r in R if lo <= r['N'] < hi and r['t'] >= 2]
    if len(a) < 10 or len(b) < 10:
        continue
    pa = sum(r['ev'] for r in a) / len(a); pb = sum(r['ev'] for r in b) / len(b)
    if pa > pb:
        npos += 1
    t5.append(['[%d, %d)' % (lo, hi), str(len(a)), '%.3f' % pa,
               '%.1f' % (sum(r['sha'] for r in a) / len(a)),
               str(len(b)), '%.3f' % pb,
               '%.1f' % (sum(r['sha'] for r in b) / len(b)), '%+.3f' % (pa - pb)])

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
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val); set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if i == 0:
                shade(cell)


p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(16); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('84 号　模数类不是那个变量')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('t = 1 的 268 行按 |Δ| mod 8 与 mod 3 切分：一个是零，一个只在 |Δ| ≥ 4096 那半边存在')
set_run_font(r, cn='楷体', size=12)

para('83 号剥到最后剩一条二元事实：t = 1 的行 Sha 为偶的概率 %.3f，t ≥ 2 是 %.3f。这一号按上一号的提议，把 t = 1 的 268 行按 |Δ| mod 8 与 mod 3 再切，看它是不是某个小模数类的效应。'
     % (sum(r['ev'] for r in S) / len(S),
        sum(r['ev'] for r in R if r['t'] >= 2) / len(R if False else [x for x in R if x['t'] >= 2])))

para('答案是一个明确的否：mod 3 的解释力是零，mod 8 有一点但它只在 |Δ| ≥ 4096 那半边，而在 |Δ| < 4096 那半边完全平——这不是模数主效应，是模数与尺寸的交互，而且这个交互是事后切出来的。真正稳的东西不是任何模数类。')

heading('1　t = 1 组的结构', 1)

para('先把这个子族说清。t = 1 意味着 |Δ| 是素判别式，即 |Δ| = p 为素数且 p ≡ 3 (mod 4)，另加 |Δ| = 4、8 两个小特例（各 1 行）。268 行里 |Δ| 从 4 到 9923。')

para('一个关键的事实让这一组的统计变得极干净：这 268 行的 Tamagawa 积全部等于 2。于是 c² = Sha 精确成立，不存在 tam = 8 那种四倍缩放。所以下面所有关于 Sha 的奇偶陈述，等价于关于 c 的奇偶陈述：c 为偶 120 行、为奇 148 行，偶数占比 %.3f。'
     % (sum(r['ev'] for r in S) / len(S)))

para('c 的取值分布是 1 有 65 行、2 有 68 行、3 有 48 行、4 有 34 行、5 有 22 行，5 以上稀疏（最大 16 一次）。也就是说这一族的 Sha 绝大部分是 1、4、9、16 这几档，奇偶各半——这个"各半"本身就是 83 号那条事实的主要内容。')

heading('2　mod 8：只剩一个符号可测', 1)

para('t = 1 组的 mod 8 只有两个可能取值：因 p ≡ 3 (mod 4)，p mod 8 只能是 3 或 7（外加 |Δ| = 4 给 4、|Δ| = 8 给 0，各 1 行）。而 p mod 8 恰好就是 Legendre 符号 (2/p)：p ≡ 7 时 (2/p) = +1，p ≡ 3 时 (2/p) = −1。')

para('所以"按 mod 8 切分"在这一族里只剩一个内容：问 (2/p) 是否影响 Sha 的奇偶。这也是这一族唯一可用的 2-进局部符号——p 在 Q(ζ₈) 里的分解型。')

caption('表 1　mod 8 与 mod 3 的主效应（t = 1，268 行）')
table(t1, widths=[1.8, 1.4, 1.6, 2.2, 2.0, 1.6, 1.0, 1.6])

para('(2/p) = −1 的 135 行给 0.504，(2/p) = +1 的 131 行给 0.397，chi² = 3.06（1 自由度），p = 0.080。差 0.107，方向是"分裂型给更少的偶 Sha"，与直觉方向也说不清。这是一条够不上显著、但也不至于当噪声扔掉的线索，所以下一节要分半看。')

heading('3　mod 3：字面上的零', 1)

para('mod 3 的两类给出 0.408 与 0.492，看起来差 0.084，chi² 只有 1.89，p = 0.170。换算成偏差缩减：加入 mod 3 之后偏差从 368.60 降到 366.71，减少 1.89，而它花掉 1 个参数——按 AIC 的口径，这一项的价值恰好等于它自己的成本，等于没有。')

para('这一点值得单独写一句，因为"三类切分必有一类偏高"是很容易被误读成信号的。mod 3 与 mod 12 给的结果几乎重合（mod 12 的 chi² 是 1.92），也印证了它不是独立信息，只是 mod 3 的搬移。')

heading('4　上下半分开：mod 8 的效应只在一半', 1)

para('把 t = 1 组按 |Δ| = 4096 切开，各 123 行与 145 行：')

caption('表 2　mod 8 在两个 |Δ| 区间内的表现')
table(t2, widths=[2.6, 1.6, 1.4, 2.2, 2.0, 1.6, 1.8])

para('上半（|Δ| ≥ 4096）：0.620 对 0.419，chi² = 5.85，p = 0.016。下半（|Δ| < 4096）：0.375 对 0.368，chi² = 0.01，p = 0.940。')

para('两半的差距不是幅度问题，是存在性问题。下半那 0.007 的差可以当作精确的零；上半那 0.20 的差如果在全样本上成立，本应给出 chi² 十几而不是 3。两个数放在一起只有一个读法：mod 8 的效应是 |Δ| 大到某个程度之后才出现的，不是这一族的固有结构。')

para('这里必须自认一条方法上的问题：按 4096 切分这个动作，是在看到整体 chi² = 3.06 之后做的，属于事后分割。它给出的是"这个效应不均匀"这一诊断，不构成"上半显著"这一结论。要把它变成结论，得在更大的样本上预先指定切分点。')

heading('5　真正在动的是尺寸', 1)

para('把 t = 1 按 |Δ| 四分位切，每档 67 行：')

caption('表 3　t = 1 内按 |Δ| 四分位')
table(t3, widths=[1.8, 3.4, 1.6, 2.4, 2.2])

para('0.328、0.403、0.552、0.507，chi² = %.2f（3 自由度），p = %.3f。mean Sha 同步是 8.07、14.63、20.21、14.94。P(Sha 偶) 随 |Δ| 上升，Q3 到 Q4 有一次回落，但整体是一条上升的线。'
     % (QX, QP))

para('于是 mod 8 与尺寸在这一族里是纠缠的，而且方向一致：|Δ| 大的一半里 mod 8 = 3 的行更多，也更容易给偶 Sha。把 mod 8 放进四分位内部看，四档的方向并不一致——Q1 是 0.30 对 0.39（反向），Q2 是 0.49 对 0.31，Q3 是 0.70 对 0.43，Q4 是 0.58 对 0.44。四档里三档同向、一档反向，反的那一档恰是 |Δ| 最小的一档。')

heading('6　扫十个模数，一个都不活', 1)

para('既然 mod 3 是零、mod 8 可疑，索性把能想到的模数都扫一遍，看有没有哪一个跳出来。每类只保留 15 行以上的类。')

caption('表 4　模数扫描（t = 1，268 行；最后一列是乘上检验次数的校正 p）')
table(t4, widths=[1.6, 2.2, 1.8, 1.2, 1.8, 2.2, 2.0], font=8.5)

para('十个模数里按 p 值最高的是 mod 11 与 mod 44，都在 0.05 上下；按 chi²/df 最高的是 mod 24 的 2.14，但它只有 3 个自由度、四类各约 65 行，小自由度下这个比值天然偏大，p 值是 0.093。校正之后全部落在 0.5 以上。')

para('为什么要盯 chi²/df 而不只看 p：随机数据下 chi² 的期望就是 df，所以比值 1.8 属于常见波动。十个模数里至少有一个越过这个门槛的概率按独立估算约 0.44。换句话说，mod 11 与 mod 44 这两个"最高"正是十次抽样里该出现的那种最高，不是信号。')

para('mod 44 与 mod 11 给出几乎相同的数也说明问题：p ≡ 3 (mod 4) 恒成立，所以 mod 44 里的 4 这一维没有信息，它退化成 mod 11。这不是两条独立线索，是同一条。')

heading('7　稳的那个不是模数，是 t', 1)

para('把 t = 1 与 t ≥ 2 放进同一批 |Δ| 带里比，答案就出来了：')

caption('表 5　同一 |Δ| 带内 t = 1 与 t ≥ 2 的对照')
table(t5, widths=[2.8, 1.6, 1.8, 2.0, 1.6, 1.8, 2.0, 1.6], font=8.5)

para('七个带里七个都是正的，差从 +0.091 到 +0.275，符号检验的 p 约 0.008（单侧）。更重要的是每一带里两组的 mean Sha 几乎相等：3.7 对 4.6、13.7 对 8.1、14.7 对 13.5、15.8 对 16.2、20.7 对 16.8、15.1 对 17.1。')

para('这一列才是这一号最有价值的东西：在同样的 |Δ| 下、在几乎相同的 Sha 幅度下，t = 1 的行 Sha 为偶的比例系统性地高 0.1 到 0.28。所以这不是"Sha 大小"的效应，纯粹是 2-部奇偶的效应。')

para('配合第 1 节的事实（t = 1 时 tam 恒为 2，故 c² = Sha），可以把这句话换成一个关于 Heegner 点指数的陈述：素判别式扭曲的指数 c 为偶的比例约 45%，其余扭曲约 27%，而两者的 Sha 平均大小相同。')

heading('8　结论与下一步', 1)

para('第一，模数类不是那个变量。mod 3 的解释力在 AIC 口径下为零；mod 8 的整体 p = 0.080，且只在 |Δ| ≥ 4096 那半边存在，下半是 p = 0.940 的精确零；十个模数扫下来没有一个在 Bonferroni 校正后存活。')

para('第二，t = 1 内的尺寸效应是真的但很弱：四分位 chi² = %.2f（3 自由度），p = %.3f，而且是单调性不完全的那种弱。它不足以解释 t = 1 与 t ≥ 2 的差，因为在同一 |Δ| 带内这个差照样在。' % (QX, QP))

para('第三，稳的只有一条：同一 |Δ| 带内，t = 1 的 P(Sha 偶) 系统性地高出 0.1 到 0.28，七带七正，且带内 mean Sha 相当。它作用在 Sha 的 2-部奇偶上，不作用在大小上。')

para('第四，这一号的检验有多大的分辨力要说清。t = 1 只有 268 行，切成两类后每类约 130 行，0.11 的差对应 chi² ≈ 3。所以这里说"没有模数效应"，准确含义是"不存在幅度大于约 0.12 的模数效应"。幅度 0.05 一级的结构完全在这个样本的盲区里。')

para('下一步不该再扫模数，该补样本。t = 1 是唯一一个可以靠提高 |Δ| 上限来扩的子族（|Δ| 为素数，密度 1/(2 ln x)，不受 genus 结构限制）。把上限从 10⁴ 提到 4×10⁴，(p/89) = +1 的素数从 268 涨到约 900，标准误减半，才能判 0.05 量级的结构。成本按 81 号的计时估：单行 L 值时间与 |Δ| 近似线性，4×10⁴ 处约 4 秒一行，900 行约一小时。这是这一族目前最划算的一次投入。')

heading('附录 A　脚本', 1)

para('_stat84.py：mod 8 / mod 3 / mod 12 / mod 24 的主效应、二维表、四分位、十个模数的扫描、c 的奇偶分布。_stat84b.py：同一 |Δ| 带内 t = 1 与 t ≥ 2 的对照、上下半的 mod 8、Fisher 精确检验。_stat84c.py：写进本号的所有数字的核准版（含 chi² 上尾的通用实现）。数据源 _c81b.res 与 _tam81.res。', size=10.5)

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('mod8 p 0.0802 | mod3 p 0.1695 | Q chi2 %.2f p %.4f | upper p 0.0156 lower p 0.9404 | npos %d' % (QX, QP, npos))