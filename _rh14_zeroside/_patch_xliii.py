# -*- coding: utf-8 -*-
"""在 d1 方法论文档中补入 4.5 / 4.6 两节、表 1 两行、结论第六条（原地写回）"""
import copy
import os
import shutil
from docx import Document
from docx.table import _Row
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

P = r'C:\Users\shtcl\Doubao\chats\2026-10-16\document\d1\路2攻防XLIII-有限判据的结构极限-36到58号方法论总结.docx'
WORK = r'C:\Users\shtcl\Doubao\chats\2026-11-21\new-chat\_edit_52_53_work'
os.makedirs(WORK, exist_ok=True)
shutil.copy(P, os.path.join(WORK, 'SOURCE_XLIII.docx'))

d = Document(P)
paras = d.paragraphs


def clone(template_p, text):
    newp = copy.deepcopy(template_p)
    runs = newp.findall(qn('w:r'))
    for r in runs[1:]:
        newp.remove(r)
    if runs:
        r0 = runs[0]
        for te in r0.findall(qn('w:t')):
            r0.remove(te)
        te = OxmlElement('w:t')
        te.text = text
        te.set(qn('xml:space'), 'preserve')
        r0.append(te)
    return newp


def find(prefix):
    for p in d.paragraphs:
        if p.text.strip().startswith(prefix):
            return p
    raise KeyError(prefix)


body_t = find('55 号的交叉二次型失效')._p
head_para = find('4.1')
assert head_para.style.name.startswith('Heading'), head_para.style.name
head_t = head_para._p

items = [
    (head_t, '4.5  命题 5：规则结构的零点刚性'),
    (body_t, '前三轮讨论分别提出三个工具：Toeplitz 算子的 Fredholm 指标、Stieltjes 连分式的周期律、再生核的固定阶微分方程。三者形式不同，要求的是同一件事——零点序列具有某种规则结构。规则结构会强制零点间距具有刚性，而这一点可以直接测量，不必等到无限维。'),
    (body_t, '若 f 是 n 阶线性 ODE 的解，则 f = Σ cᵢuᵢ，任意解的零点被各基解的零点交错约束（Sturm 比较）。对二阶情形，间距趋于常数。Bessel J₀ 是标准例：前四百个零点的间距变异系数为 4.4 × 10⁻⁴，最大最小比 1.009。'),
    (body_t, 'ζ 不是这样。前五百个零点（γ ≤ 811.18）的间距均值 1.5973、标准差 0.7538，变异系数 0.4719，最大最小比 22.19。按窗口切开，九个连续子窗口的变异系数在 0.357 到 0.447 之间，随窗口增大不收敛。扣除间距随 log γ 的光滑下降后，残差变异系数仍有 0.3835；归一化间距的方差 0.2227，接近 GUE 的 Wigner 值 0.178，远离 Poisson 的 1。两边相差三个数量级：有 ODE 就有刚性，ζ 没有刚性。'),
    (head_t, '4.6  命题 6：自由参数循环'),
    (body_t, 'de Branges 的路线是这一族里最完整的一个：取 Hermite–Biehler 函数 E，构造再生核空间 H(E)；若 Ξ ∈ H(E)，则 Ξ 的零点全实。工具本身没有问题，Aronszajn 的再生核理论是干净的。'),
    (body_t, '问题在两个位置。其一，正定性是免费的：K(w, z) = ⟨K_z, K_w⟩ 是内积，任何再生核自动正定，所以“证明无限维正定”不产生信息，真正要证的是 Ξ ∈ H(E)。其二，Conrey 与 Li 在 2000 年指出 de Branges 要求的条件等价于 RH，于是“挑一个 E 使 Ξ ∈ H(E)”就是 RH 的另一种说法。'),
    (body_t, '这个循环有一个可辨认的形状：E 是自由参数，Ξ 固定；要 Ξ ∈ H(E)，须挑与 Ξ 零点相容的 E；而相容的判据正是零点位置。用零点位置挑 E，再用 E 证零点位置。命题 4 至此有了三种形态——代数等价（45 号的 (M)）、结构等价（55 号的惯性）、自由参数循环（本节）。'),
]

ref = body_t
for tmpl, text in items:
    newp = clone(tmpl, text)
    ref.addnext(newp)
    ref = newp
print('sections inserted')

# ---- 表 1 追加两行 ----
tbl = d.tables[0]
rows = [
    ['Toeplitz 指标', 'Fredholm 指标即缠绕数', '命题 5', '指标为整数，对位置偏差敏感度恒为零；Ξ 的偶性使 wind ≡ 0', '计数不变量，非位置量'],
    ['RKHS / 固定 ODE', '再生核 + 显式微分方程', '命题 5 + 6', '间距 CV 0.472 对 Bessel 4.4e−4；Ξ ∈ H(E) 等价于 RH', '刚性差 10³ 倍；自由参数循环'],
]
for vals in rows:
    tr = copy.deepcopy(tbl.rows[-1]._tr)
    tbl._tbl.append(tr)
    row = _Row(tr, tbl)
    for i, v in enumerate(vals):
        cell = row.cells[i]
        p = cell.paragraphs[0]
        rs = p.runs
        for r in rs[1:]:
            r._element.getparent().remove(r._element)
        if rs:
            rs[0].text = v
print('table rows appended, now', len(tbl.rows))

# ---- 结论加第六条 ----
anchor = find('第五，本系列到此可以收口')
newp = clone(body_t, '第六，规则结构这一族可以一次封完。Toeplitz 周期、连分式周期、ODE 刚性三者同源：都要求零点序列有刚性，而实测间距变异系数 0.472 对 Bessel 的 4.4 × 10⁻⁴，差三个数量级。这一族不必再试，除非有人给出一个不要求规则结构的算子或空间构造——目前没有。')
anchor._p.addnext(newp)
print('conclusion appended')

d.save(P)
print('saved')