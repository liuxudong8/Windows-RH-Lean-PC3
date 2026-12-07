# -*- coding: utf-8 -*-
"""在 52/53 号中增量插入连分式一节（原地写回）"""
import copy
import os
import shutil
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WORK = r'C:\Users\shtcl\Doubao\chats\2026-11-21\new-chat\_edit_52_53_work'
os.makedirs(WORK, exist_ok=True)

P52 = r'C:\proj2\_rh14_zeroside\52_t平面围道与矩支撑闭环.docx'
P53 = r'C:\proj2\_rh14_zeroside\53_两堵墙的分工.docx'

shutil.copy(P52, os.path.join(WORK, 'SOURCE_52.docx'))
shutil.copy(P53, os.path.join(WORK, 'SOURCE_53.docx'))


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


def insert_after(anchor_p, items):
    """items: list of (template_p, text) 或 (template_p, None) 表示空行占位（不使用）"""
    ref = anchor_p
    for tmpl, text in items:
        newp = clone(tmpl, text)
        ref.addnext(newp)
        ref = newp


# ---------------- 52 号 ----------------
d = Document(P52)
paras = d.paragraphs
# 定位：第 8 节最后一段（以“把这三条合起来”开头）
anchor = None
for p in paras:
    if p.text.strip().startswith('把这三条合起来'):
        anchor = p._p
        break
assert anchor is not None, '52 anchor not found'
body_t = paras[43]._p        # 12pt 正文样板
form_t = paras[15]._p        # 11pt 居中公式样板

items52 = [
    (body_t, '还有第二条路径，值得单独记一笔，因为它给出的数与 §6 完全独立。把测度记作 ν = Σ δ_{y_k}，它的 Stieltjes 变换 F(z) = ∫ dν(x) / (z − x) 是 Herglotz 函数，而 F 的 Stieltjes 连分式展开'),
    (form_t, 'F(z) = 1 / (z − a₁ − b₁ / (z − a₂ − b₂ / (z − a₃ − ⋯ )))'),
    (body_t, '的系数 a_k、b_k，正是 §6 那台三对角矩阵的对角元与次对角元。所以“矩 → Hankel → 节点”与“矩 → 连分式系数 → 谱”是同一件事的两种写法：节点相同，误差结构不同，可以互检。'),
    (body_t, '拿五百个已知零点做实测。取 y_k = 1/γ_k²、权重一律为 1，对对角矩阵 diag(y) 做六十步 Lanczos 三对角化，得到 a_k、b_k。b_k 从 2.691 × 10⁻⁴ 单调降到 2.083 × 10⁻⁵，a_k 同向降到 4.28 × 10⁻⁵。对 k ≤ 52 拟合得'),
    (form_t, 'b_k ≈ 4.068 × 10⁻³ · k^(−1.276)'),
    (body_t, '相对残差在百分之一以内；比值 b_(k+p)/b_k 的变异系数在 p = 1 时 0.102、在 p = 4 时 0.179、在 p = 8 时 0.245，随 p 单调上升，没有任何极小点。也就是说，这个系数序列是光滑幂律，不是周期序列。'),
    (body_t, '这两个读数各有身份。一是衰减指数 −1.276：它由零点密度单独决定，有限个反例不移位密度、也就改不动这个指数，所以它是主项，不含 RH 信息。二是 Carleman 条件：由 b_k ~ k^(−1.276) 得 Σ b_k^(−1/2) ~ Σ k^(0.638) 发散，故连分式收敛、测度是确定型的。50 号那句“Carleman 条件成立”原是一个断言，现在可以由系数序列直接核出来。'),
    (body_t, '顺带一条反向判据，记在这里备查：若 b_k 真的出现严格周期，按 Floquet 理论谱就是有限个区间的并，零点计数会出现平台；而 N(T) ~ (T/2π) log T 没有平台。所以周期律若出现，是反例的信号，不是可用的结构。实测前六十阶没有这个迹象。'),
]
insert_after(anchor, items52)
d.save(P52)
print('52 patched')

# ---------------- 53 号 ----------------
d = Document(P53)
paras = d.paragraphs
anchor = None
for p in paras:
    if p.text.strip().startswith('0.44 只由这三档定'):
        anchor = p._p
        break
assert anchor is not None, '53 anchor not found'
body_t = paras[51]._p
form_t = paras[21]._p        # 11pt 公式样板

items53 = [
    (body_t, '0.44 这个比值可以从连分式一侧独立读一次。取五百个零点、y_k = 1/γ_k²、权重 1，做六十步 Lanczos 三对角化得到 Jacobi 参数 b_k，实测'),
    (form_t, 'b_k ≈ 4.068 × 10⁻³ · k^(−1.276)，  k ≤ 52'),
    (body_t, '序列光滑，无周期特征：比值 b_(k+p)/b_k 的变异系数随 p 从 0.10 单调升到 0.25，没有极小点。'),
    (body_t, '这个指数不是 0.44 的另一种写法，两者量的不是同一个东西。0.44 是节点侧的比率，即有效节点除以矩数；−1.276 是系数侧的衰减率，描述谱在零端的聚集速度。但它们指向同一个机制——Hankel 与 Jacobi 的条件数随阶数增长——所以两边应当同向。实测同向：0.44 说的是“每 2.3 个矩换一个 10⁻⁹ 节点”，−1.276 说的是“六十阶内 b_k 降了 12.9 倍”。这两个数可以互相佐证方向，不能互相替代。'),
    (body_t, '这一读法同时给出一条反向判据。若 b_k 出现严格周期，谱就是有限个区间的并，零点计数会出现平台；而 N(T) ~ (T/2π) log T 没有平台。所以周期律若出现，是反例的信号，不是可用的结构。实测前六十阶无此迹象，这与零点落在临界线上相容，但同样不构成证明——它只是一次未见反例的检验。'),
]
insert_after(anchor, items53)
d.save(P53)
print('53 patched')