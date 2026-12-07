# -*- coding: utf-8 -*-
"""68 号补注：修正 -8 行（Cassels 平方性）"""
from docx import Document

P = r'C:\proj2\_rh14_zeroside\68_周期作为单位_L比Omega与SHA的定位.docx'
d = Document(P)

# 1) 表 3（docx 中第 3 个表，索引 2）的 -8 行
t = d.tables[2]
row = None
for r in t.rows:
    if r.cells[0].text.strip() == '−8':
        row = r
        break
assert row is not None
row.cells[2].paragraphs[0].runs[0].text = '2'   # ∏c_p
row.cells[4].paragraphs[0].runs[0].text = '1'   # 反解 #SHA

def set_text(par, new):
    for r in par.runs[1:]:
        r._element.getparent().remove(r._element)
    if par.runs:
        par.runs[0].text = new
    else:
        par.add_run(new)

done = []
for par in d.paragraphs:
    tx = par.text

    # 2) §4 的 Tamagawa 列表
    if '−3 的 Tamagawa 积为 2' in tx:
        set_text(par, tx.replace('−8 为 1，−19 为 2', '−8 为 2，−19 为 2'))
        done.append('P_tamagawa')

    # 3) §4 关于 -8 的整段
    if tx.startswith('−8 是另一个值得记的点'):
        set_text(par,
            '−8 是一个必须记下的例外，也是本版对初稿的唯一实质订正。它的 L/Ω 精确等于 2，'
            'torsion 为 1，故公式给 ∏c_p·#SHA = 2。而 Cassels 定理要求 #SHA 是完全平方'
            '（该 twist 的 L(1) ≠ 0，rank 0，由 Kolyvagin 知沙群有限，定理适用），'
            '所以 #SHA 只能是 1，∏c_p 必须是 2。这个 2 只能落在 p = 2：曲线 y²+y = x³−8x²−8x '
            '在 2 处为 additive reduction，Tate 算法给出的 c₂ 取 2 与平方性相容。'
            '初稿把 c₂ 记作 1，反解出 #SHA = 2，是错的；修正后 #SHA(E^{−8}) = 1，'
            'P_Δ 仍等于 P，倍数不变。')
        done.append('P_dash8')

    # 4) §8 结论四
    if tx.startswith('四、反解出 #SHA'):
        set_text(par,
            '四、反解出 #SHA(E^{−19}) = 4；其余四个分裂判别式的沙群均为 1。'
            '初稿对 −8 记 ∏c_p = 1 并反解出 #SHA = 2，与 Cassels 平方性冲突，'
            '已按 §4 订正为 ∏c_p = 2、#SHA = 1。66 号的“4”由此获得算术身份。')
        done.append('P_concl4')

assert len(done) == 3, done
d.save(P)
print('patched:', done)