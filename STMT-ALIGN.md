# 陈述对齐：389a1 / 37a1 —— 哪些项由谁验

一句话：**主语已经钉死，数值还没有全部搬进 Lean。** 这张表把 389a1 的每一项拆开，
逐项回答"这一项由谁验"：kernel、PARI，还是"没人验，我们在引用"。

机器部分（可复跑）：

```
lake build BSD                       # 含 BSD/StmtAlign.lean
python certs/gen_stmt_align.py       # PARI 复算，打印并核对
python certs/gen_stmt_align.py --emit --verify
```

- `BSD/StmtAlign.lean` — 系数、方程、判别式、点在曲线上，kernel 收口；对外命题是命名过的 `Prop`。
- `certs/gen_stmt_align.py` + `certs/STMT-ALIGN.json` — 导子、挠、秩、生成元、调节子、`a_p`，PARI 复算，带 sha256。
- 本文件 — 把两侧并排，标出**缺口在哪一格**。

## 1. 389a1：逐项并排

Lean 对象 `BSD.Found.W389 = [0,1,1,-2,0]`，即 `y² + y = x³ + x² − 2x`。

| # | 项 | 外部来源 | PARI 复算 | Lean 对象 | 谁验 | 状态 |
|---|---|---|---|---|---|---|
| 1 | 系数 `[a₁,a₂,a₃,a₄,a₆]` | Sage 文档 `create_key_and_extra_args('389.a1')` 给出 `(0,1,1,-2,0)` | 同一个向量（作为输入） | `Stmt.W389_a1 … a6`（`rfl`） | kernel | **定理** |
| 2 | 方程 `y²+y=x³+x²−2x` | LMFDB / Cremona 同一模型 | 输入模型 | `Stmt.W389_equation`（`↔`，`linarith`） | kernel | **定理** |
| 3 | 判别式 `Δ = 389` | — | `E.disc = 389` | `Found.W389_Δ`（`norm_num`） | kernel | **定理** |
| 4 | 导子 `N = 389` | LMFDB 389.a1 导子 389 | `ellglobalred → 389` | **无对象** | PARI + 文献 | **Lean 无** |
| 5 | 模型极小性 | LMFDB 用的就是这个模型 | `ellminimalmodel` 后系数不变 | 无 | PARI | 数值 |
| 6 | 挠平凡 | LMFDB `torsion trivial` | `elltors → 1, []` | 无 | PARI + 文献 | 数值 |
| 7 | 秩 `= 2` | LMFDB rank 2；arXiv 1610.08729 引 Cremona | `ellrank → 2` | `Stmt.claim_rank389`（`Prop`，未证） | **无** | **未证** |
| 8 | 秩 `≥ 2` | — | 高度矩阵 `det H = 0.15246… > 0` | `certs/aE389_indep_cert.json` | PARI | 数值证据 |
| 9 | 生成元 | Stein: `E(ℚ)=⟨(0,0),(−1,1)⟩` | `ellgenerators → [(0,0),(1,0)]` | `Found.O389`、`Found.G389` | kernel 只验"在曲线上" | **部分** |
| 10 | 调节子 | LMFDB `Reg = 0.1524601779…` | `det H = 0.152460177943143751624324757…` | `GrHChain389` 的括号 | PARI + 文献 | 数值 |
| 11 | `a_p`（5,7,13,17） | — | `−3, −5, −3, −6` | 无 | PARI | 数值 |
| 12 | `L″(1)/2` | 硬编码 `0.759316500288` | 未从 L 级数复算 | `GrHChainHyp389.Lpp` 字段 | **无** | **引用** |

第 9 行的坑值得单说：**我们点的 `(1,0)` 不是 Stein 写的 `(−1,1)`。** 两者不矛盾——
PARI 验证 `(−1,1) = −(0,0) + (1,0)`，所以 `{O389, G389}` 与 `{(0,0),(−1,1)}` 生成同一个格。
但外人拿 LMFDB 的生成元列表逐字比，会先看到"不一致"。表里必须写清这一点，
否则第一轮核对就停在名词之争上。

第 12 行的交叉验证（意外收获）：

```
Reg_PARI × Ω_引用 = 0.1524601779431437516… × 4.98042512171 = 0.759317
硬编码 Lpp                                        = 0.759316500288
差                                                = 4.1 × 10⁻¹³
```

差值正好在 `Ω` 只保留 12 位有效数字的量级上（截断误差 ×0.1525 ≈ 7.6e−13）。
所以这不是"碰上了"，是 `L″/2 = Reg·Ω·∏c·#Ш` 在 `∏c = 1`、`#Ш = 1`、挠平凡下的算术恒等式
——其中 `Reg` 现在有独立来源，`Ω` 和 `#Ш` 仍是引用。

## 2. 37a1：同一张表

Lean 对象 `BSD.Found.W37 = [0,0,1,-1,0]`，即 `y² + y = x³ − x`。

| # | 项 | 外部来源（LMFDB 37.a1 行，直接读到的） | PARI 复算 | Lean 对象 | 谁验 | 状态 |
|---|---|---|---|---|---|---|
| 1 | 系数 | `[0,0,1,-1,0]` | 同 | `Stmt.W37_a1 … a6` | kernel | **定理** |
| 2 | 判别式 | 37 | 37 | `Found.W37_Δ` | kernel | **定理** |
| 3 | 导子 | 37 | 37 | 无 | PARI + 文献 | Lean 无 |
| 4 | 挠 | `trivial` | `1, []` | 无 | PARI + 文献 | 数值 |
| 5 | 秩 | 1 | `ellrank → 1` | `Stmt.claim_rank37`（未证） | 无 | 未证 |
| 6 | 生成元 | `[(0,0)]` | `[(0,0)]`，一致 | `Found.P0_37` | kernel 只验在曲线上 | 部分 |
| 7 | 调节子 | `0.051111408` | `0.0511114082399688402…` | 无 | PARI + 文献 | 数值 |

## 3. 口径：`mwRank` 的 `toNat` 陷阱

对外只能说：

```
mwRankCard W389 = 2          -- 即 Module.rank ℤ E(ℚ) = 2（Cardinal）
```

不许说：

```
mwRank W389 = 2              -- 错，除非先有 Mordell–Weil 有限生成
```

理由是一行等式，已作为定理放在 `BSD/StmtAlign.lean`：

```
Stmt.mwRank_eq_toNat : mwRank W = (mwRankCard W).toNat     -- rfl
```

`Cardinal.toNat` 在无限基数上取 `0`。所以 `mwRank` 等于真秩 **当且仅当** `rank < ℵ₀`，
也就是有限生成——而有限生成正是 `BSD/MWFinite.lean` 里还缺的那块（Stoll 四条剩两条）。

这条不是洁癖：外部工具拿 `mwRank W389 = 2` 当我们的陈述去核，会得到一个假命题，
而它和真命题只差一个隐式前提。写错一次，后面所有数字都跟着陪葬。
闭包检查（`_check_stmt.lean`）：`W389_equation`、`points_on_curve`、`mwRank_eq_toNat`
全部只依赖 `propext / Classical.choice / Quot.sound`。

## 4. 这张表证不了什么

- **`rank ≤ 2` 上界**：没有。高度矩阵只给下界；上界要 2-下降 + 生成元覆盖。
  第 7 行"秩 = 2"在 Lean 侧目前只是一个没证也没反驳的 `Prop`。
- **导子**：Lean 里没有导子对象。`Δ = N` 对这两条半稳定曲线成立，是**巧合被我们引用**，
  不是定理。任何"Lean 证明了 389a1 的导子是 389"的说法都是越界。
- **挠结构**：无 Mordell–Weil 群论，`elltors` 的输出只是数值证据。
- **数值常数**：`det H > 0` 是 200 位浮点判定，不是证明；`Ω`、`#Ш`、`Lpp` 仍是引用。

## 5. 编号与来源

- Lean 侧行号：`BSD/StmtAlign.lean`、`BSD/Foundation.lean`；闭包转储 `_check_stmt.lean`。
- PARI 侧：`certs/STMT-ALIGN.json`（schema `bsd-stmt-align/0.1`，含 `sha256_of_body`），
  PARI/GP 2.19.1，`\\p 60`。
- 外部：LMFDB `37.a1` 行（导子/判别式/秩/挠/调节子/生成元/系数，直接读到）；
  `389.a1` 的模型与秩见 Sage 文档 `create_key_and_extra_args('389.a1')` 与
  arXiv:1610.08729（引 Cremona）；生成元 `⟨(0,0),(−1,1)⟩` 见 Stein 2010 讲义。
  **`389.a1` 的 LMFDB 行没有逐字拉到**，所以本表第 1、3、7 行的"外部来源"是上面三处，
  不是 LMFDB 表头。要补齐这一格，需要有人能打开 LMFDB 页面核对一遍。
