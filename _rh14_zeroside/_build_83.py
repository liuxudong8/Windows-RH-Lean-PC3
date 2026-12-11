# -*- coding: utf-8 -*-
"""83 号 docx：h 的 2-部与奇部"""
import math
from collections import Counter, defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\83_h的两部分都不是那个变量.docx'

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
    Nn = -d
    t = (1 if Nn % 2 == 0 else 0) + dop(Nn)
    sh = 2 * cc * cc // tam[d]
    R.append(dict(d=d, N=Nn, c=cc, h=h, sha=sh, tam=tam[d], t=t,
                  h2=v2(h), hodd=h >> v2(h), s2=v2(sh),
                  has4=1 if v2(h) > t - 1 else 0))
R.sort(key=lambda r: r['N'])
TOT = len(R)
tcnt = Counter(r['t'] for r in R)
has4n = sum(r['has4'] for r in R)
s2cnt = Counter(r['s2'] for r in R)


def ols(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((v - mx) ** 2 for v in xs)
    return None if sxx == 0 else sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sxx


def rank(v):
    n = len(v); s = sorted(range(n), key=lambda i: v[i]); r = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and v[s[j + 1]] == v[s[i]]:
            j += 1
        avg = (i + j) / 2.0
        for k in range(i, j + 1):
            r[s[k]] = avg
        i = j + 1
    return r


def spear(x, y):
    n = len(x)
    if n < 8:
        return None
    rx, ry = rank(x), rank(y)
    mx = sum(rx) / n; my = sum(ry) / n
    num = sum((rx[i] - mx) * (ry[i] - my) for i in range(n))
    den = math.sqrt(sum((v - mx) ** 2 for v in rx) * sum((v - my) ** 2 for v in ry))
    return num / den if den else None


# 多元回归 log Sha ~ logN + log hodd + h2
X = [[1.0, math.log(r['N']), math.log(r['hodd']), float(r['h2'])] for r in R]
Y = [math.log(r['sha']) for r in R]
A = [[sum(X[i][a] * X[i][b] for i in range(len(X))) for b in range(4)] for a in range(4)]
B = [sum(X[i][a] * Y[i] for i in range(len(X))) for a in range(4)]
for i in range(4):
    p = max(range(i, 4), key=lambda j: abs(A[j][i]))
    A[i], A[p] = A[p], A[i]; B[i], B[p] = B[p], B[i]
    for j in range(i + 1, 4):
        f = A[j][i] / A[i][i]
        for m in range(i, 4):
            A[j][m] -= f * A[i][m]
        B[j] -= f * B[i]
coef = [0.0] * 4
for i in range(3, -1, -1):
    coef[i] = (B[i] - sum(A[i][j] * coef[j] for j in range(i + 1, 4))) / A[i][i]
pred = [sum(coef[j] * X[i][j] for j in range(4)) for i in range(len(X))]
my = sum(Y) / len(Y)
R2 = 1 - sum((Y[i] - pred[i]) ** 2 for i in range(len(Y))) / sum((v - my) ** 2 for v in Y)

# MH 分层
K = 10
strata = [[] for _ in range(K)]
for i, r in enumerate(R):
    strata[min(K - 1, i * K // TOT)].append(r)
mh_rows = []
num = den = 0.0
sa = se = sv = 0
for i, s in enumerate(strata):
    a = sum(1 for r in s if r['h2'] == 0 and r['s2'] > 0)
    b = sum(1 for r in s if r['h2'] == 0 and r['s2'] == 0)
    cc_ = sum(1 for r in s if r['h2'] > 0 and r['s2'] > 0)
    dd = sum(1 for r in s if r['h2'] > 0 and r['s2'] == 0)
    n = len(s)
    num += a * dd / n; den += b * cc_ / n
    sa += a; se += (a + b) * (a + cc_) / n
    sv += (a + b) * (cc_ + dd) * (a + cc_) * (b + dd) / (n * n * (n - 1))
    mh_rows.append([str(i + 1), '%d–%d' % (s[0]['N'], s[-1]['N']), str(n),
                    str(a), str(b), str(cc_), str(dd),
                    '%.2f' % ((a * dd) / (b * cc_)) if b * cc_ else '—'])
MHor = num / den
MHchi = (abs(sa - se) - 0.5) ** 2 / sv
MHp = 0.5 * math.erfc(math.sqrt(MHchi / 2))
mh_rows.append(['合并', '—', str(TOT), str(sa), '—', '—', '—', '%.2f' % MHor])

# 全样本口径的 P(Sha 偶)
S1 = [r for r in R if r['t'] == 1]
S2 = [r for r in R if r['t'] >= 2]
P1 = sum(1 for r in S1 if r['s2'] > 0) / len(S1)
P2 = sum(1 for r in S2 if r['s2'] > 0) / len(S2)

# 去掉 t=1
R2s = [r for r in R if r['t'] >= 2]
K2 = 10
st2 = [[] for _ in range(K2)]
for i, r in enumerate(R2s):
    st2[min(K2 - 1, i * K2 // len(R2s))].append(r)
sa2 = se2 = sv2 = 0
for s in st2:
    a = sum(1 for r in s if r['h2'] <= 1 and r['s2'] > 0)
    b = sum(1 for r in s if r['h2'] <= 1 and r['s2'] == 0)
    cc_ = sum(1 for r in s if r['h2'] > 1 and r['s2'] > 0)
    dd = sum(1 for r in s if r['h2'] > 1 and r['s2'] == 0)
    n = len(s)
    if n < 2:
        continue
    sa2 += a; se2 += (a + b) * (a + cc_) / n
    sv2 += (a + b) * (cc_ + dd) * (a + cc_) * (b + dd) / (n * n * (n - 1))
chi2b = (abs(sa2 - se2) - 0.5) ** 2 / sv2
p2b = 0.5 * math.erfc(math.sqrt(chi2b / 2))

# 表：t × has4
t4rows = [['t（2-秩+1）', 'has4', '行数', 'mean |Δ|', 'mean h₂', 'P(Sha 偶)', 'mean Sha']]
for t_ in sorted(set(r['t'] for r in R)):
    for h4 in (0, 1):
        s = [r for r in R if r['t'] == t_ and r['has4'] == h4]
        if len(s) < 25:
            continue
        t4rows.append([str(t_), str(h4), str(len(s)),
                       '%.0f' % (sum(r['N'] for r in s) / len(s)),
                       '%.2f' % (sum(r['h2'] for r in s) / len(s)),
                       '%.3f' % (sum(1 for r in s if r['s2'] > 0) / len(s)),
                       '%.2f' % (sum(r['sha'] for r in s) / len(s))])

# 表：mean Sha by t and window
w = [(512, 2048), (2048, 4096), (4096, 10001)]
t5 = [['|Δ| 区间'] + ['t=%d' % t_ for t_ in (1, 2, 3)]]
for lo, hi in w:
    row = ['[%d, %d)' % (lo, hi)]
    for t_ in (1, 2, 3):
        s = [r for r in R if lo <= r['N'] < hi and r['t'] == t_]
        row.append('%.2f（%d 行）' % (sum(r['sha'] for r in s) / len(s), len(s)) if len(s) >= 25 else '—')
    t5.append(row)

# 表：奇部斜率
t6 = [['t', '行数', 'log|Δ| 斜率', '残差对 log h_odd 斜率']]
for t_ in (1, 2, 3):
    s = [r for r in R if r['t'] == t_]
    b1 = ols([math.log(r['N']) for r in s], [math.log(r['sha']) for r in s])
    res = [math.log(r['sha']) - b1 * math.log(r['N']) for r in s]
    b3 = ols([math.log(r['hodd']) for r in s], res)
    t6.append([str(t_), str(len(s)), '%+.3f' % b1, '%+.3f' % b3])

t7 = [['t（=2-秩+1）', '行数', '占比', '2-秩', '说明'],
      ['1', str(tcnt[1]), '%.1f%%' % (100 * tcnt[1] / TOT), '0', '|Δ| 为素判别式，h 必为奇数'],
      ['2', str(tcnt[2]), '%.1f%%' % (100 * tcnt[2] / TOT), '1', ''],
      ['3', str(tcnt[3]), '%.1f%%' % (100 * tcnt[3] / TOT), '2', ''],
      ['4', str(tcnt[4]), '%.1f%%' % (100 * tcnt[4] / TOT), '3', ''],
      ['5', str(tcnt[5]), '%.1f%%' % (100 * tcnt[5] / TOT), '4', '仅 2 行，后面全部合并']]

# ---- 文档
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
r = p.add_run('83 号　h 的两部分都不是那个变量')
set_run_font(r, cn='黑体', size=18, bold=True)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('按 2-部与奇部拆开、再按素判别式个数分层之后，82 号那条负相关基本消失；只剩一个二元事实')
set_run_font(r, cn='楷体', size=12)

para('82 号把 c² 拆成局部因子乘 Sha，结论是 h 的影响落在 Sha 上、控制 ∏c_p 之后还在。这一号按上一号末尾提的方案往下走：把 h 拆成 2-部与奇部，再按 genus 层控制，看 Sha 到底跟哪一部分走。')

para('结论先说：两部分都不单独说话。Sha 只认 h 的总大小，两个部分的系数几乎相同；而那个"总大小"的负相关，在同 genus 层内被吸收掉了大半。真正留下来的不是一个连续相关，是一个二元事实——见第 4 节。')

heading('1　怎么拆', 1)

para('对负判别式，素判别式分解 D = d₁d₂⋯d_t 唯一，t 是奇素数个数加二部分的一档。genus 理论给出 2-秩 = t − 1，于是')

formula('h = 2^(t−1) · 2^extra · h_odd，　extra = v₂(h) − (t−1) ≥ 0')

para('extra > 0 就是 4-秩至少为 1（Rédei 判据那一层），extra 更大则 8-秩出现。这样 h 被切成三块：genus 决定的 2^(t−1)、4-秩及以上给的 2^extra、以及奇部 h_odd。第一块是结构常数，后两块才是变量。')

caption('表 1　样本的 genus 结构（%d 行非零）' % TOT)
table(t7, widths=[2.6, 2.0, 2.2, 1.8, 7.4])

para('两个顺带的事实：4-秩 ≥ 1（即 extra > 0）的行有 %d 个，占 %.1f%%；8-秩 ≥ 1 的 %d 个。另外 t = 1 完全等价于 h 为奇数——2-秩为 0 时 2-Sylow 平凡。这条等价后面会用上，因为它是整份数据里唯一一个"结构"与"数值"完全绑死的地方。'
     % (has4n, 100.0 * has4n / TOT, sum(1 for r in R if r['h2'] > r['t'])))

para('另一个必须先摆出来的分布：v₂(#Sha) 取 0 的 %d 行、2 的 %d 行、4 的 %d 行、6 的 %d 行、8 的 %d 行。也就是说 Sha 有 %.1f%% 是奇数，2-部一旦出现至少是 4。'
     % (s2cnt[0], s2cnt[2], s2cnt[4], s2cnt[6], s2cnt[8], 100.0 * s2cnt[0] / TOT))

heading('2　两部分的系数几乎相同', 1)

para('先不分层，直接把 log Sha 对 log|Δ|、log h_odd、h₂ 做回归：')

formula('log #Sha = %.4f + %.4f·log|Δ| %+.4f·log h_odd %+.4f·h₂，　R² = %.4f'
        % (coef[0], coef[1], coef[2], coef[3], R2))

para('关键不在 R²（只有 %.2f，噪声占大头），在两个负系数的比值：h₂ 每加一档（2-部翻倍）给 Sha 乘 %.3f，奇部每翻倍给 Sha 乘 %.3f。两个数在误差内一样。'
     % (R2, math.exp(coef[3]), math.exp(coef[2])))

para('这句话的含义要说透：Sha 不认 h 是怎么分解的，只认 h 有多大。如果 2-Selmer 结构是驱动量，h₂ 的系数应该显著大于奇部的系数——因为 2-部才携带 Selmer 的 2-进信息，奇部与 2-Selmer 无关。实测没有。')

para('这里必须记一条不一致，不能掩盖：换用秩相关，奇部几乎没关系——控制 log|Δ| 之后 partial(Sha, log h | log|Δ|) = −0.191，拆开是 h₂ 给 −0.091、log h_odd 给 −0.006。秩相关说奇部没关系，对数尺度回归说奇部斜率 −0.59。两者矛盾，说明这个关系被少数大 Sha 值主导，不在整体排序里。结论要按"弱且不稳健"来记，不能用它做推论。')

heading('3　2-部那个信号被 t = 1 全部吸收', 1)

para('第 2 节里 h₂ 的系数虽然与奇部相当，但符号是负的——2-部越大 Sha 越小。按 Kolyvagin 那一路的直觉这仍然是反的，所以值得单独查。先看最粗的二元量：Sha 是否为偶数（即 Sha 的 2-部是否非平凡）。按 |Δ| 十分位分层做 Mantel-Haenszel：')

caption('表 2　h 奇 × Sha 偶，按 |Δ| 十分位分层（a = h 奇且 Sha 偶，b = h 奇且 Sha 奇，c/d 为 h 偶的两格）')
table(mh_rows, widths=[1.6, 3.6, 1.4, 1.2, 1.2, 1.2, 1.2, 1.8], font=8.5)

para('合并 OR = %.3f，χ² = %.2f（1 自由度），p ≈ %.0e。十层里每一层的 OR 都在 1.6 以上，没有哪一层单独撑着。表面上这是一个很硬的结果：h 为奇数的行，Sha 为偶的概率是 h 为偶数的行的两倍多。'
     % (MHor, MHchi, MHp))

para('但这个检验有一个致命的混杂：h 为奇数完全等价于 t = 1，而 t = 1 又完全等价于"|Δ| 是素判别式"。所以"h 奇"这个标签同时标记了两件事——2-Sylow 平凡，以及判别式只有两个素因子（或一个，连二部分都不算）。要分清，只能在 t ≥ 2 的行里再问一次同样的问题。')

para('结果是：只留 t ≥ 2 的 %d 行，按 |Δ| 十分位分层，h₂ ≤ 1 与 h₂ > 1 的 Sha 偶比例 O = %.0f、E = %.1f、χ² = %.2f、p ≈ %.2f。归零。'
     % (len(R2s), sa2, se2, chi2b, p2b))

para('所以第 2 节那个"2-部越大 Sha 越小"的系数，来源不是 2-部本身，是 t = 1 那一组 —— 而 t = 1 组的 h 恒为奇数，h₂ 恒为 0，它在回归里充当了一个被识别成 h₂ 的哑变量。这是一次典型的哑变量伪装成连续效应。')

heading('4　4-秩也不管用，Sha 的大小对 t 不敏感', 1)

caption('表 3　按 t 与 4-秩（has4: h₂ > t−1）分组')
table(t4rows, widths=[2.4, 1.4, 1.4, 2.2, 1.8, 2.4, 2.2])

para('三件事同时读。一是 4-秩：在同样的 t 里，has4 = 1 的行 P(Sha 偶) 都比 has4 = 0 略低，方向一致但幅度小（t = 2 是 0.260 对 0.303，t = 3 是 0.258 对 0.285），只有 t = 4 反过来且样本只有 79 行。4-秩不是驱动量，它连方向都说不上稳。')

para('二是大小：mean Sha 在 t = 1 到 t = 4 之间是 15.52、16.93→14.85、12.70→12.35、15.71→16.55，全部挤在 12–17。t 从 1 变到 3，2-秩从 0 变到 2，Sha 的均值没动。')

para('三是控制 |Δ| 窗口之后更平：')

caption('表 4　mean Sha 按 t 与 |Δ| 窗口（样本 ≥ 25 才列）')
table(t5, widths=[3.6, 3.6, 3.6, 3.6])

para('这一节的结论可以写得很硬：genus 结构（t、2-秩、4-秩）对 Sha 的大小没有任何可测的影响。它唯一动的东西是 Sha 的 2-部奇偶，而且是朝反直觉的方向。')

heading('5　唯一活下来的：奇部斜率也在 t = 1 里', 1)

para('回过头看奇部。把 log|Δ| 的斜率先拟合掉，残差再对 log h_odd 回归：')

caption('表 5　奇部斜率按 t 分开（控制 log|Δ|）')
table(t6, widths=[1.8, 2.0, 3.6, 4.4])

para('t = 1 给 −0.282，t = 2 给 −0.129，t = 3 给 −0.126。也就是说，82 号那条"控制局部因子之后仍在"的负相关，三分之二在 t = 1 组里，而那组的 |Δ| 全是素数。t ≥ 2 的残余只有 −0.13，配上 0.11 的 R²，几乎等于没有。')

para('到这里可以对 82 号的判断做降级。82 号写的是"h 的效应是全球的、落在 Sha 上，未被 ∏c_p 吸干"。这句话在字面上没错（控制 Tamagawa 后相关确实还在），但层次找错了：它主要不是 h 的效应，是 |Δ| 的素因子结构（t = 1 对 t ≥ 2）的效应，而且只作用在 Sha 的 2-部奇偶上，不作用在它的大小上。')

heading('6　剩下那一个真问题', 1)

para('剥到底只剩下一条：t = 1 的行（|Δ| 是素判别式、类群 2-Sylow 平凡，%d 行），Sha 为偶的概率是 %.3f；t ≥ 2 的行（%d 行）是 %.3f。按 |Δ| 十分位分层后每层 OR 都 > 1.6。'
     % (len(S1), P1, len(S2), P2))

para('这条反直觉的方向值得记下来：素判别式的扭曲，局部条件最少、2-Selmer 应该最"干净"，按常规直觉 Sha 应该更常是奇数；实测反而更常是偶数。三条可能的解释：一是 c 的奇偶性在素判别式上有特殊结构（c 为偶则 Sha 必偶，当 tam = 2 时 c² = Sha，两者奇偶同步）；二是 (Δ/89) = +1 的筛选与 |Δ| 的素性在 2-进侧有耦合，我们没查；三是这一族 Heegner 点的指数在素判别式上确实有已知的奇偶偏置，只是我们不知道那条定理。')

para('下一号该做的不是再扩样本，是把这一条推到一个能被定理击中的形式：固定 t = 1，把 268 行按 |Δ| mod 8 与 |Δ| mod 3 再切，看 P(Sha 偶) 是否只依赖某个小的模数类。若依赖，它是局部可算的；若不依赖，它是一个新的族级现象。这一步不需要 quadclassunit，成本仍是一条 L 值。')

heading('附录 A　脚本与数据', 1)

para('_stat83.py：h 的 2-部/奇部回归、按 (t, |Δ| mod 8) 分层的偏相关。_stat83b.py：h₂ × v₂(Sha) 列联表、4-秩分组。_stat83c.py：t、has4、h₂ 三者分离的三控表。_stat83d.py：Mantel-Haenszel 分层检验（全样本与 t ≥ 2 子样本）。数据源 _c81b.res（c 与 h）、_tam81.res（∏c_p）。', size=10.5)

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))
print('MH OR %.3f chi %.2f p %.2e | t>=2 chi %.2f p %.3f' % (MHor, MHchi, MHp, chi2b, p2b))