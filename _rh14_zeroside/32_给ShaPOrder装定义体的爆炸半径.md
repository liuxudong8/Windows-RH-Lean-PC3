# 给 ShaPOrder 装定义体的爆炸半径：一次量级误判

## 引用面只有四个文件，对象层却要另起一个项目（32 号，接 31 号）

31 号里我把 L2 写成"给 `SelmerLayer.lean:38` 一个定义体，最小可行形状是 `Nat.card (Sha E p)`"。**这一句错了两个数量级。** 清点之后是三句话：

1. **引用面很小**：`ShaPOrder` 全库只有 4 个文件、36 处，其中 25 处在我们自己的 `GrHChain389`，7 处在 `Sha11_389`，3 处在 `SelmerLayer` 自身，1 处是注释。所以"改名字会炸一片"这个担心不成立——**爆炸半径不在引用，在对象**。
2. **`Nat.card (Sha E p)` 不可达**：它要求 `Sha E p` 先是一个 `Type`（带群结构与有限性），而 mathlib 没有 Selmer 群、没有 Tate–Shafarevich 对象、没有数域 adele 上的受限直积与连续上同调。这不是改一行，是另起一个对象层项目。
3. **真正该先动的不是定义体，是 `SelmerLayer` 那四条关系 axiom**：`SelDim E` 不带 `K`、不带 `p`，却被断言等于 `Rank E K + ShaCorank E p` 对所有 `K`、所有 `p` 成立——这在形式上等价于"秩不随扩域增长"且"corank 与 p 无关"。后者数学上为假，而项目自己的 docstring 已经承认了三分之二。

## §1 引用面清点

**表 1　`ShaPOrder` 的引用分布（全库）**

| 文件 | 出现次数 | 性质 |
| --- | --- | --- |
| `GrHChain389.lean` | 25 | 我们自己的链（结构字段 + 收口定理） |
| `Sha11_389.lean` | 7 | 别名 1 处 + 两处 `rw` + 三条定理陈述 |
| `SelmerLayer.lean` | 3 | 声明 1 + 关系 axiom 2 |
| `_check_grh_chain.lean` | 1 | 注释 |
| `EulerSystem.lean`、`Main.lean`、`RankTwo389.lean` | 0 | 只经别名间接接触 |

四条关系 axiom 的真实消费者同样稀薄：

**表 2　`SelmerLayer` 关系型 axiom 的调用点**

| axiom | 别名 | 真实调用点 |
| --- | --- | --- |
| `sel_dim_eq_rank_add_sha_corank` | `Sha11_389:42` | `Sha11_389:338`（传 `Rat`） |
| `sha_p_descent_order` | `Sha11_389:46` | `Sha11_389:399`（`Rat`）、`:442`（`Rat`） |
| `sel_p_order_eq_p_pow_dim` | `Sha11_389:50` | `Sha11_389:408`（`K389a1`） |
| `sel2_rank_bound` | `Sha11_389:54`、`RankTwo389:43` | `Sha11_389:325`、`RankTwo389:82`、`Main:260` |

合计：7 处调用、5 处别名。**这就是全部。** 也就是说，`SelmerLayer` 改形状，代码侧一天能收完；收不完的只有数学侧。

## §2 四条候选做法

**表 3　候选定义体与代价**

| 做法 | 需要什么 | 代码成本 | 内容收益 | 结论 |
| --- | --- | --- | --- | --- |
| A：`Sha E p` 作为 `Type` + `Nat.card` | 对象层（见 §3） | 另起项目 | 真降（`sha_pos`/`sha_square` 成定理） | **不可行** |
| B：`structure ShaData`（`order`/`pos`/`square`）+ 一条 `shaData` axiom | 无 | 半天 | 近零（仅把两条断言搬到上游） | 可做，但别当降强度 |
| C：收紧 `K`、`p` 依赖（把 `∀K ∀p` 改成 `K = ℚ`、定点 `p`） | 无 | 半天 | **修正假陈述** | **建议先做** |
| D：`structure ShaPoint389`（只针对 389a1 定点） | 无 | 两小时 | 近零 | 与 B 同类 |

B 与 D 的诚实定性：它们把"函数值"换成"带字段的结构值"，闭包里的 axiom 条数**不变**（仍是 1 条），只是 `sha_square`、`sha_pos` 从链的假设表里消失、出现在上游字段里。**这是记账搬家，不是强度下降。** 31 号 §3 里我把 B 类做法隐含当成 L2，是这个误判的来源。

## §3 为什么 A 不可达：对象清单

要做 `Sha E p : Type`，至少需要下列四件，缺一不可：

1. **数域的 adele 环 / 受限直积**：`A_K = ∏'_v K_v`，含有限位与无穷位。
2. **连续（profinite）Galois 上同调**：`H¹(G_K, E[p])`，`G_K` 是 profinite 群，`E[p]` 是离散模。
3. **Selmer 子群**：`Sel_p(E) = ker(H¹(G_K, E[p]) → ∏_v H¹(K_v, E[p]))` 的局部化核对。
4. **Ш 作为商/核**：`Sha E p = Sel_p(E) / E(K)/pE(K)`，并证其有限（这才是 G1）。

mathlib 现状：`WeierstrassCurve` 与椭圆曲线群律有；**adele 环、受限直积、profinite 群上同调、Selmer 群四件都没有**（此项为按模块名检索的粗判，**未逐项核** mathlib 文件树）。所以 A 的代价不是一个 sprint，是把 BSD 项目的入口从"代数几何"移到"数域 adele 上的上同调"，而后者正是 G1 的实质内容——**你以为在改写法，其实在补 G1 的对象层。**

这也解释了为什么 G1 一直"开放"：不是没人想证，是没有对象可证。有限性不是一条定理，是一个 `Type` 的 `Finite` 实例。

## §4 形式可满足 ≠ 语义为真

这里必须区分两件事，否则会重犯 28 号那类混淆：

- **形式层**：`SelmerLayer` 那八条在 Lean 里可满足。取 `Rank ≡ 2`、`ShaCorank ≡ 0`、`SelDim ≡ 2`、`SelPOrder ≡ 呆定值`、`ShaPOrder ≡ SelPOrder / p^2`，全部成立。**所以推不出 `False`，闭包是干净的。**
- **语义层**：这些断言说的是真实对象。`SelDim E` 不带 `p`，`ShaCorank E p` 带 `p`，等式对所有 `p` 成立 ⟹ corank 与 p 无关；而 `ShaCorank` 按定义是 p-primary 部分的 corank，不同 `p` 当然不同。同理 `SelDim E` 不带 `K` 而右边带 `Rank E K` ⟹ 秩与 `K` 无关。**这两条在真实对象上都是假的。**

形式可满足保住了"没矛盾"，保不住"能对账"。这正是 28 号说"强度位置下移一层"之后剩下的那一层：**可满足性已证，语义未对齐。**

`sel2_rank_bound` 的审计注已经把话说透了一半——原文写着"取 `K` = 大扩域时 `2^rank(E/K)` 可能超过 `#Sel₂(E/ℚ)`，本式会**假**"，并且"所有调用点目前都传 ℚ 或 K389a1"。**自己的文档承认一条 axiom 在一般形式下为假，这比"没有定义体"严重得多。**

## §5 四条关系 axiom 的形式缺陷

**表 4　依赖抹除的逐条形态**

| axiom | 缺陷 | 真实对象上 | 修法 |
| --- | --- | --- | --- |
| `sel_dim_eq_rank_add_sha_corank` | `SelDim E` 缺 `K`、缺 `p` | 断言"秩与 K 无关"且"corank 与 p 无关"，均假 | 去 `K` 形参、`p` 定点 |
| `sha_p_descent_order` | `ShaPOrder E p` 缺 `K`，右边含 `Rank E K` | 同上，对 `K` 为假 | 去 `K` 形参 |
| `sel_p_order_eq_p_pow_dim` | 前置 `ShaCorank E p = 0` 已足够，但 `SelDim E` 仍缺 `p` | 在 `K` 上尚可（`SelDim` 不带 K，右边也不带 K） | 只改 `SelDim` 的 `p` |
| `sel2_rank_bound` | `∀E ∀K` 无前提 | 文档自认对扩域为假 | 加 `K = ℚ` 前提 |

修法 C 的具体形状（不新增对象、不改引用面）：

\[ \texttt{axiom sel\_dim\_eq\_rank\_add\_sha\_corank}\ (E : \texttt{Type})\ (p : \mathbb{N}) :\ \texttt{SelDim}\ E\ p = \texttt{Rank}\ E\ \mathbb{Q} + \texttt{ShaCorank}\ E\ p \]

即把 `K` 形参从等式两侧同时去掉，`SelDim` 补上 `p`。这样等式两侧的依赖对上了，"假陈述"变成"在 ℚ 上的真陈述"。代价是 7 处调用点各改一个实参。

## §6 建议顺序

1. **先做 C**（收紧 `K`、`p`）。半天，修掉三条形式缺陷中最硬的两条，让 `SelmerLayer` 从"语义为假"回到"语义待证"。
2. **B/D 可选**，但必须在文档里写明"记账搬家，非降强度"，否则会重复 31 号那次误判。
3. **A 不做**，除非决定正面补 G1 的对象层——那时它是主项目，不是一步。

## §7 未核与证据索引

引用面、调用点、axiom 陈述均为实读与全库检索。**未核**：mathlib 是否真无 adele/受限直积/连续上同调（按模块名粗判）、修法 C 的逐点改动清单、`Sha11_389:416` 那条收口定理在 C 之后是否仍闭合。

**表 5　证据索引**

| 主题 | 位置 |
| --- | --- |
| `ShaPOrder` 声明 | `SelmerLayer.lean:38` |
| `SelDim`／`ShaCorank`／`SelPOrder` | `SelmerLayer.lean:28, 31, 41` |
| 四条关系 axiom | `SelmerLayer.lean:45, 51, 61, 71` |
| `sel2_rank_bound` 的自认 | `SelmerLayer.lean` 其 docstring（"审计注"） |
| 别名 | `Sha11_389.lean:42, 46, 50, 54`；`RankTwo389.lean:43` |
| 调用点 | `Sha11_389.lean:325, 338, 399, 408, 442`；`RankTwo389.lean:82`；`Main.lean:260` |
| `Rank`／`Curve389a1`／`K389a1` | `EulerSystem.lean:44, 136, 140` |
| 收口定理 | `Sha11_389.lean:416` |
| 上一轮收口 | 本系列 31 号 §3、§7 |
| 可满足性口径 | 本系列 28 号 |
