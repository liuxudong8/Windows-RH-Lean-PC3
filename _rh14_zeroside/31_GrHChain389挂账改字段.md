# GrHChain389 挂账改字段：九条 axiom 的逐条裁定

## 上一轮"9 降 4"的口径订正，与 L1/L2/L3 三层改法（接 30 号之后）

上一轮我在对话里给了两条判断：`sha_order_at_least_one` 可以十分钟降为定理、九条 axiom 能净降到四条。**这两条都要订正。** 去读 `ShaPOrder` 的定义之后就清楚了：它不是一个群阶，它是 `SelmerLayer.lean:38` 里的一条不透明 axiom 函数

\[ \texttt{axiom\ ShaPOrder\ (E : Type)\ (p : \mathbb{N})\ :\ \mathbb{N}} \]

`Sha11_389.lean:38` 只是给它起了个别名。于是"群的阶必然 ≥ 1"这条结构事实**根本用不上**——因为没有一个群。同理 `sha_square_389` 也不是 Cassels 平方性，因为 `ShaPOrder` 不是基数，Cassels 定理的结论形式与它不相干。

本篇的结论因此不是"9 降 4"，而是三句：

1. **病根不在条数，在 `ShaPOrder` 没有定义体。** 现在链的结论"$\#\Sha = 1$"是关于一个**自由函数**的定理，不是关于真实 $\Sha$ 的定理。这是"空壳"的准确含义——不是"由矛盾推出"（那已在 2026-11-27 修掉，`anchor_consistent_389:169-173` 给了显式实数模型），而是**结论不指向对象**。
2. **可行的改法是把九条挂账收成一个结构，全局 axiom 由九降一。** 剩下的那一条不是数学假设，是"存在一个满足这些字段的实例"，且该实例可满足性已被证明。
3. **下游影响面比预想小。** `Main.lean:8` 只 import 不引用；三个探针引用两个名字。用"同一文件内收口"的写法，名字可以全部保留，零改动。

## §1 病根的准确位置

`ShaPOrder` 的上游链条是：

\[ \texttt{SelmerLayer.lean:38}\ \texttt{axiom ShaPOrder}\ \longrightarrow\ \texttt{Sha11\_389.lean:38}\ \texttt{noncomputable abbrev} \]

它没有定义体，也没有与任何群或集合关联。由此派生三件事：

- `sha_order_at_least_one (E) (p) : 1 ≤ ShaPOrder E p` 不可由结构导出。它是对一条自由函数的额外约束——若取 $\texttt{ShaPOrder} \equiv 0$ 则此条为假。**我上一轮说"群非空即可证"是错的，此处收回。**
- `sha_square_389 : ∃ m, ShaPOrder = m^2` 同理：它是自由函数的一个附加条件，不是 Cassels 的推论。
- 整个链可满足：取 $\texttt{ShaPOrder} \equiv 1$、$\Omega = 4.98042512171$、$\texttt{Reg} = 0.1524601779$、$\texttt{Lpp} = 0.7593165002$，九条同时成立。**所以没有 `False`，但也没有 $\Sha$。**

这解释了为什么 21 号与 24 号反复出现"边际产出零"：不是证明不够长，是结论端没有对象承接。

## §2 九条逐条裁定

**表 1　九条 axiom 的现状与裁定**

| 条 | 现形 | 裁定 |
| --- | --- | --- |
| `Lpp389` | `axiom : ℝ` | 降为结构字段（参数） |
| `Omega389` | `axiom : ℝ` | 降为结构字段（参数） |
| `Reg389` | `axiom : ℝ` | 降为结构字段（参数） |
| `omega_bracket_389` | 区间锚点 | 降为两个子字段 |
| `reg_bracket_389` | 区间锚点 | 降为两个子字段 |
| `mellin_tail_bound_389` | 数值 + 解析 | 降为字段；可拆两半 |
| `fine_bsd_389` | 猜想 | 降为字段 |
| `sha_square_389` | 声明 | 降为字段（**不是定理**） |
| `sha_order_at_least_one` | 声明 | 降为字段（**不是定理**） |

其中只有一条值得多说：`Lpp389`、`Omega389`、`Reg389` **不能**写成有理字面量。因为 `fine_bsd_389` 要的是精确等式，而真值只能给到 $10^{-19}$ 的数值一致；一旦把 $L''(1)/2$ 截成 $759316500288/10^{12}$，等式立刻为假。所以这三个对象只能作为**自由参数**进入结构，不能作为常量定义。**这是本轮一个反直觉的发现：对象声明不可降，挂账才可降。**

## §3 L1/L2/L3 三层改法

**L1（形式层，本周可做，零数学家成本）**

把九条收成一个结构，定理改成条件式：

```lean
structure GrHChainHyp389 where
  Lpp       : ℝ
  Omega     : ℝ
  Reg       : ℝ
  omega_lo  : (4.9804 : ℝ) ≤ Omega
  omega_hi  : Omega ≤ (4.9805 : ℝ)
  reg_lo    : (0.1524600 : ℝ) ≤ Reg
  reg_hi    : Reg ≤ (0.1524602 : ℝ)
  mellin    : |Lpp| ≤ 857 / 1000
  fine_bsd  : (ShaPOrder Curve389a1 11 : ℝ) * (Omega * Reg * 1) = Lpp
  sha_square : ∃ m : ℕ, ShaPOrder Curve389a1 11 = m ^ 2
  sha_pos   : 1 ≤ ShaPOrder Curve389a1 11
```

于是 `sha_bound_three_from_chain` 与 `sha11_one_of_grh_fine_bsd_389` 变成 `GrHChainHyp389 → …` 的条件定理。再补一条实例

```lean
axiom hyp389 : GrHChainHyp389
```

旧名字保留为对 `hyp389` 的应用，所以 `_check_g5.lean`（5 处 `#print`）、`_check_grh_chain.lean` 两处**不需要改一个字**。唯一的例外是 `sha_order_at_least_one`：它原是 `∀ E p` 的多态断言，无法收进单点实例，已收紧为 `sha_order_at_least_one_389`（链上信息不减，见 §7）。

净账：全局 axiom **九 → 一**；假设面变成**十一个具名字段**，每条可逐项对账；一致性风险从"九条分散断言"收成"一个实例的可满足性"，而后者已有 `anchor_consistent_389` 式的显式见证。

若要把这一条也消掉，得拆成两个模块（`GrHChain389.lean` 零公理 + `GrHChain389Hyp.lean` 一条实例），代价是三个探针各加一行 import。**我建议先做不拆的版本**：一与零的差别在记账口径，不在数学内容，而拆模块会动到探针。

**L2（接口层，需工程量）**

给 `ShaPOrder` 一个定义体。最小可行形状是把 `SelmerLayer.lean:38` 的那条 axiom 换成

\[ \texttt{ShaPOrder}\ E\ p := \texttt{Nat.card}\ (\text{Sha}(E)[p]) \]

或退一步，换成一个 `structure ShaObj` 上的投影，只要"它是某个集合的基数"这条信息进入类型，`sha_pos` 与 `sha_square` 就会从假设变成结构引理与条件定理（平方性仍需有限性，即 G1）。注意这一步的爆炸半径：`SelmerLayer` 的八条 axiom 是全库 Sha 侧的头，动它要连带 `Sha11_389`、`SelmerFree`、`SelmerDescent`。

**L3（内容层，真数学）**

把 `mellin_tail_bound_389` 与 `fine_bsd_389` 变成定理。前者卡在环 1 的 $C_1$ 显式化（台账标"未做"，路径是 Bach/Rosser 型零点枚举 + 显式公式余项，不需 GRH）；后者是秩 2 精细 BSD，猜想级，**永远留着**。所以 L3 最多能消一条。

**表 2　三层之后的目标账**

| 层 | 全局 axiom | 假设字段 | 说明 |
| --- | --- | --- | --- |
| 现在 | 9 | 0 | 九条分散断言 |
| L1 后 | 1 | 11 | 收成一个实例，名字不变 |
| L2 后 | 1 | 9 | `sha_pos`、`sha_square` 变引理/条件定理 |
| L3 后 | 1 | 8 | 仅 `mellin` 可消，`fine_bsd` 永留 |

## §4 下游影响面

**表 3　引用盘点**

| 引用方 | 引用内容 | 形状改动后的处理 |
| --- | --- | --- |
| `Main.lean:8` | 只 `import BSD.GrHChain389`，正文无任何引用 | 不受影响（已验证全文无 `GrHChain`／`ShaPOrder` 引用行） |
| `_check_g5.lean` | 5 处 `#print axioms`，含 `sha11_one_of_grh_fine_bsd_389` | 名字保留即通过 |
| `_check_grh_chain.lean` | 1 处 `#print axioms`，注释里提到 `sha_square_389` 等 | 同上 |
| `_audit_20261127.lean` | 1 处 `#print axioms` | 同上 |

`Main.lean` 的八条闭环不受影响，这一点值得强调：389a1 这条链在 `Main` 里是**孤立子树**，只挂着一条 import。所以"改形状"与"改内容"在这里可以分开做——先改形状是安全的。

顺带一条：`Sha11_389.lean` 与 `SelmerLayer.lean` 也有 `ShaPOrder` 的引用（分别 7 处与 3 处），它们是 L2 的爆炸半径，不是 L1 的。

## §5 净账与下一步

一句话结论：**九条 axiom 能降成一，降不到零；而那"一"不是数学假设，是一个已被证明可满足的实例。** 真正该改的不是条数，是 `ShaPOrder` 没有定义体这件事——它决定了"$\#\Sha=1$"现在指向一个自由函数而不是 $\Sha$。

顺序建议：先 L1（形状、零风险、名字不变），验证 `lake build` 与三个探针的重跑；再评估 L2 的爆炸半径；L3 独立推进、不阻塞。

## §6 未核与证据索引

本篇的 `ShaPOrder` 无定义体、九条 axiom 的现形、三个探针的引用位置，均为实读；`Main.lean` 无引用是全文检索结论。L1 已落盘并实测（见 §7）。**未做**：L2 的爆炸半径逐文件清点、`ShaObj` 的最小定义形状设计、环 1 的 $C_1$ 证明化。

编译状态：`lake build BSD.GrHChain389` 成功（1177 jobs），三个探针重跑全部 `EXIT=0`，回执已落盘。

**表 4　证据索引**

| 主题 | 位置 |
| --- | --- |
| `ShaPOrder` 不透明声明 | `SelmerLayer.lean:38` |
| 别名 | `Sha11_389.lean:38` |
| 九条 axiom | `GrHChain389.lean:111, 114, 118, 136, 140, 182, 189, 241, 245` |
| 分母结构与下界定理 | `GrHChain389.lean:124, 154` |
| 锚点可满足性见证 | `GrHChain389.lean:169-173` |
| 组合真证 | `GrHChain389.lean:207-234` |
| 收口定理 | `GrHChain389.lean:253` |
| `Main` 的挂靠 | `Main.lean:8` |
| 探针 | `_check_g5.lean`、`_check_grh_chain.lean`、`_audit_20261127.lean` |
| 空壳史 | 本系列 24 号《剥 rank389a1 环债》 |
| 边际产出 | 本系列 21 号《误差三分类与边际产出零》 |

## §7 实测回执（2026-12-01，改动已落盘）

L1 已按 §3 的形状落到 `C:\proj2\BSD\GrHChain389.lean`，`lake build BSD.GrHChain389` 通过（1177 jobs），三个探针重跑全部 `EXIT=0`。`#print axioms` 的实测结果：

**表 5　收口前后的依赖面（实测）**

| 目标 | 改动前自有 axiom | 改动后自有 axiom |
| --- | --- | --- |
| `omega_reg_pos_389` | 2（Ω、Reg 区间） | 1（`hyp389`） |
| `omega_reg_min_bound_389` | 2 | 1 |
| `mellin_tail_bound_389` | 1 | 1（投影自字段） |
| `fine_bsd_389` | 1 | 1（投影自字段） |
| `sha_square_389` | 1 | 1（投影自字段） |
| `sha11_one_of_grh_fine_bsd_389` | 6 | 1 |

`sha11_one_of_grh_fine_bsd_389` 的完整闭包现在是五条：

\[ \texttt{propext},\ \texttt{Classical.choice},\ \texttt{Quot.sound},\ \texttt{Curve389a1},\ \texttt{hyp389},\ \texttt{ShaPOrder} \]

即：三条逻辑公理 + 两条上游对象声明（`Curve389a1` 在 `EulerSystem`、`ShaPOrder` 在 `SelmerLayer`）+ **本模块一条** `hyp389`。九条里那八条已从闭包里消失。

另外两件实测发现：

1. `sha_order_at_least_one` 的多态形式无法收进单点实例，已收紧为 `sha_order_at_least_one_389`。这是 §3 里我说"名字全保留"的唯一失准处，此处订正。
2. `_audit_20261127.lean` 里的 `BSD.Main.*` 是**过期名字**——`Main.lean` 的命名空间是 `BSD`（`Main.lean:39`），不是 `BSD.Main`。这个探针在改动前就编不过（`Unknown constant` 四条），所以 28 号 §6 那批 `#print axioms` 一直拿不到回执，原因之一就在此。已改为 `BSD.*`，现在 `EXIT=0`。这是探针债，不是链的债。

新增探针：`BSD\_check_g389_l1.lean`（九条目标逐条 `#print`），回执 `_check_g389_l1.out`；编译日志 `C:\proj2\build_g389_l1.txt`。
