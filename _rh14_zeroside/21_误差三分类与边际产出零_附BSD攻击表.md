# 误差三分类、边际产出归零与 BSD 攻击表

日期：2026-11-27　|　范围：20 号实测的收束 + BSD 侧侦察与攻击排序　|　库：`F:\F\BSD_GRH_RH\RH_14\lean`（175,190 个 `.lean`）、`C:\proj2\BSD`（726 个文件）

## 0　五条结论

1. 245 棵树里的 3 个根错，恰好一类一个：A 预算不足、B 局部改写、C 归约发散。修错之前先看树，不看错误。
2. `DataLevel:137` 属 A 类，一行 `set_option` 修好，olean 5,343,544 B；但**对 53 个级联的边际产出是 0**，不是 53。
3. `eGamE` 属 C 类，四次实验全部不收敛，判词是"归约发散"，不是"预算不足"。
4. 镜像库内**没有 BSD 陈述本身**；`Selmer` 1627 处、`Tamagawa` 477 处这类计数是虚的，同名词不同义。
5. 我们自己的 BSD 两条线（37a1 弱 BSD、389a1 秩 2）欠账清楚，攻击表 10 行，可动的只有 4 行。

## 1　误差三分类

245 棵树 189 通过 / 56 失败，根错 3 个、级联 53 个。三个根错各占一类，不是巧合，是三类生成机制的完整样本。

| 类 | 特征 | 判据（怎么认出来） | 实例 | 代价 |
|---|---|---|---|---|
| A 预算不足 | 实例存在，心跳不够 | 同一文件把 `maxHeartbeats` 抬到 3 万即过 | `DataLevel:137` | 1 行 `set_option` |
| B 局部改写 | 实例真缺，需降层重构 | 抬预算无效、报"合成不出"，但目标类型合理 | `DegreeSingleAdd:121` | 12 行 |
| C 归约发散 | `whnf` / `isDefEq` 不收敛 | 抬预算、填空、再抬预算，爆点漂移但都不收敛 | `eGamE:156`、`RTensorInjectiveOfPowSmulEqBot:93` | 重写构造，小时级 |

三类的识别顺序有实用价值：先抬 3 万心跳做一次二分（过就是 A，不过就排除 A），再判断目标类型是否合理（不合理是笔误，合理就是 B 或 C），最后看"填空后爆点是否漂移"（漂移即 C）。

## 2　边际产出归零：一条被实测推翻的因果链

20 号曾据"三个根错"推测 `DataLevel` 一松，53 个级联就全过。实测推翻。

| 检查项 | 结果 |
|---|---|
| 53 个级联中只依赖 `DataLevel` 的 | **0** |
| 同时依赖 `DataLevel` 与 `NegOneNeOne` 的 | 13 |
| 走别的缺失链的 | 40 |
| `DataHost` 的 8 条 import 是否含 `DataLevel` | **不含** |

真实链条只有一条：`NegOneNeOneUnitsZmodFour` → `FinalGroup` → `TowerFieldFoundations` → `FrobeniusOrbits\Galois` → `RealSubfieldLeCompositum` → `DataHost` → `RhoDetPrimeEqMuTildeMulChiPow` → `SchurIrreducible` → `SymmetrisationInjective`。

结论口径：**报错图只暴露第一个缺失 import，真实爆炸半径与"修哪个"无关**。三个根错里，`NegOneNeOne` 才是 53 的全部来源，`DataLevel` 是 0，`Statement` 也是 0。

## 3　eGamE：归约发散的四次实验

`NegOneNeOneUnitsZmodFour.lean:154` 的 `def eGamE` 自身没编过，`:163`/`:310` 报 `Unknown identifier eGamE` 只是下游症状。

| # | 设定 | 结果 | 耗时 |
|---|---|---|---|
| 1 | 原样（默认 200,000 心跳） | `whnf` 超时 | 200,000 心跳 |
| 2 | `maxHeartbeats 1000000` | 仍 `whnf` 超时 | 70 s |
| 3 | 把 `quotientKerEquivOfSurjective _` 的洞填成 `(phiE s)` | `isDefEq` 超时（爆点变了） | 39 s |
| 4 | 填空 + `maxHeartbeats 2000000` | 仍 `whnf` 超时 | 112 s |

发散根源：`GamE s := GalL (s+2) ⧸ Subgroup.zpowers ((-1,1,1))`（`abbrev`）与 `quotientKerEquivOfSurjective (phiE s)` 产出的 `GalL ⧸ (phiE s).ker` 要做定义性同一，而 `phiE = prodMap (mk') id` 的 `ker` 要先穿透 `prodMap` 的 `ker`（两个 `comap ⊥` 的交），再叠上 `(ZMod (2^n))ˣ × ℤˣ × ℤˣ` 的右结合与目标类型的左结合。这是 C 类，判"不再投入"——它解锁的 53 个全在 RH 侧，而 RH 已停投。

## 4　BSD 侧侦察：镜像库里的关键词计数

全库逐文件 `str.count` 扫描，175,190 个文件。

| 关键词 | 次数 | 关键词 | 次数 |
|---|---|---|---|
| `BSD` / `Birch` / `Swinnerton` / `weakBS` | 0 / 0 / 0 / 0 | `Selmer` | 1627 |
| `GrossZagier` / `Kolyvagin` / `Heegner` | 0 / 0 / 0 | `LFunction` | 4057 |
| `analyticRank` / `MordellWeil` / `HasseWeil` | 0 / 0 / 0 | `Sha `（带尾空格） | 529 |
| `TateShafarevich` | 5 | `Tamagawa` | 477 |
| `rootNumber` | 88 | `EllipticCurve` | 171 |
| `regulator`（小写） | 76 | `rank0` / `rankEqOne` | 32 / 6 |

两个计数必须打折，否则会误判资产规模：

- `Tamagawa` 477 处基本是 `TamagawaSpecialUnitary` / `TamagawaNumberSU`，即 SU 的 Tamagawa 数（质量公式），与椭圆曲线的 Tamagawa 数同名词不同义。
- `EllipticCurve` 171 处集中在 `AbelianVarietyTheory\Proofs\UnitaryExistence\`，是 CM 椭圆曲线的存在性陈述，不是 Mordell–Weil 群。

真正的可用接口只有三处，且都停在定义层：

- `Formalism\GaloisCohomology\Statement.lean:75` `def Sha`、`:78 shaLen`、`:82 Sha2Zl`、`:111 PTSha`——参数化在 `LData F Ω l` 上的形式化 Sha。
- `GroundTheory\GlobalFields\TateThesis\HeckeLFunction.lean`、`GroundTheory\AutomorphicForms\GL2\GJLocalZeta.lean`——L 函数的函数方程与根数侧。
- `AbelianVarietyTheory\BlockTheory\TorsionBlocks\SelmerRankVanishing.lean`、`SelmerCrystallineCocycles.lean`、`NonGaloisCusps\SelmerSumLargePrime.lean`——Selmer 条件与阶。

## 5　我们自己的 BSD 两条线

| 线 | 载体 | 状态 |
|---|---|---|
| 37a1 弱 BSD | `C:\proj2\BSD`，`weak_BSD_37a1` | 已组装；闭包 11 条数学公理（库 16 条：Main 9 + LSeries5 7） |
| 389a1 秩 2 | `RankTwo389.lean`、`Sha11_389.lean` | `rank_two_389 = le_antisymm`，`#print axioms` 不含 `rank_389a1` |

37a1 侧闭包里真正的承重点只有三个：C7（`|Sel₂| = 2` ⟹ 秩 ≤ 1）、C8（Kolyvagin：`L(E⁵,1) ≠ 0` ⟹ 秩 0）、C9（`twist_decomposition`）。C6（7P′ 非扭）、C1–C4（Deligne + 自守 L）风险在"不可形式化"，不在"可能错"。

389a1 侧四锚点自洽：Ω = 4.98042512171、Reg = 0.152460177943144、∏c = 1、`L''/2` = 0.759316500288，反推 `#Ш_pred = 1.0000000000004`。Ш 的整体有限性（G1）是真开放问题。

## 6　BSD 攻击表

按欠账编号排，不是按难度排。"类"沿用第 1 节的三分类。

| # | 靶 | 库里可借 | 攻法 | 判据 | 类 |
|---|---|---|---|---|---|
| 1 | C7 `rank_E_Q_le_one`（2-下降结构） | `SelmerRankVanishing`、`SelmerCrystallineCocycles`、`SelmerSumLargePrime`；自建 `TwoDescent.lean` | `0 → E/2E → Sel₂ → Ш[2] → 0` 写成正合列 + 秩-零化度，`\|Sel₂\| = 2` 只作数据输入 | `sel2_rank_bound` 由 axiom 变 theorem；389a1 同族一并解 | B |
| 2 | C6 `rank_E_Q_ge_one`（约化理论） | `Formalism\LocalRingCardinality`（已建，`DataLevel.olean` 5.34 MB）+ 局部域 | 把"7P′ 分母含 3"换成"约化单射 + `E.torsion` 有限 ⟹ 非扭" | 去掉 Silverman 挂账，只留 7P′ 枚举复核 | B |
| 3 | B1–B3 数值钉死 | `PeriodIntegrals\PrimesDyadicRS`、`SizeWindowBrackets` 一族 | `Lprime_E1` 从"LMFDB 12 位"改成区间定理 + `native_decide` 表 | `Lprime_E1_interval` 由 axiom 变 theorem | A |
| 4 | A1 `analyticRank`（占位定义） | `HeckeTheoremFE`、`HeckeLFunction`、`GJLocalZeta` | 用 s=1 零点阶的真定义替换占位，函数方程已有骨架 | 定义层可替换；"阶"需解析延拓全链，只做一半 | B |
| 5 | G2 `#Ш[11]` 只证有限、未定阶 | 自建 `Sha11_389.lean`、`SelmerCrystallineCocycles` | 11-descent 求阶 + Cassels 平方性约束 | 阶定死，R7 平方性逐 p 一致 | B |
| 6 | G5 秩 2 显式常数 | 我们 RH 侧的 Weil 显式公式机器、零点计数、`SizeWindowBrackets` | Brummer–Murty 秩 0 推广到秩 2，导数误差放大显式化 | `N₀ < 4` 由经验余量变严格常数 | C |
| 7 | C9 `twist_decomposition` | `Foundations\GaloisRepresentations` | 表示分解可做实；MW ⊗ ℚ 分解仍要有限生成 | 做完仍是 axiom，判不划算 | C |
| 8 | C8 Kolyvagin（Euler 系统） | `GaloisCohomology\Statement` 的 Sha/PTSha；自建 `EulerSystem.lean` | 把"文献定理"改成"Selmer 阶 = 0 的有限下降" | 需 Kolyvagin 下降本身形式化，现状不可达 | C |
| 9 | A2 `mwRank` | 无 | 无 | mathlib 无 MW 定理，任何曲线都绕不过，判死 | C |
| 10 | G1 秩 ≥ 2 的 Ш 有限性 | 无 | 无 | 真开放（BSDG），不碰 | 停 |

## 7　一条要单说的发现

`Formalism\GaloisCohomology\Statement.lean` 是 Sha 的定义文件，而 20 号的第二个根错 `:97` 就落在它的 `PTCokerAt` 上——在 Pi 型 `∀ v : D.S, H2 (...)` 上合成不出 `HasQuotient`。

两件事必须分开：

- 修它**对 RH 的边际产出仍是 0**（`_reach.py` 已测，`Statement:97` 解锁 0 个），但它是 BSD 的 Sha 资产。所以该修，理由与 RH 审计无关，且大概率属 A/B 类（Pi 型上的 `Submodule` 商 notation，一行级改写）。
- 修完不等于能用。库里所有 Selmer/Sha 都是参数化在 `LData F Ω l` 上的形式化对象，不是某条曲线的 Ш。落到 389a1 要把 `LData` 与 `ρ_E` 嫁接一次，**成本在嫁接，不在 instance**。我们自己的 `Sha11_389.lean` 仍是一线。

## 8　建议顺序

与 `rank2_status.md` 的 G2 → G5 顺序有一处不同：把两条同族欠账合并先打。

1. **P0 · C7 族**——37a1 的 `rank_E_Q_le_one` 与 389a1 的 `sel2_rank_bound` 是同一 2-下降结构，一次攻坚抵两条挂账，也是唯一能同时改进两条线的动作。
2. **P1 · G2 定阶**——无新猜想，直接加固 `Sha11_389` 的闭包强度。
3. **P2 · G5**——唯一原创数学，且正好吃我们 RH 侧的显式公式资产；也是唯一可能出论文的一条。
4. **P3 · `Statement:97`**——服务 BSD 资产，不计入 RH 审计产出。

明确不做：C8（Kolyvagin 形式化）、C9、A2、G1。

## 9　口径与回滚

- `src\Formalism\LocalRingCardinality\DataLevel.lean` 已带 `set_option synthInstance.maxHeartbeats 100000`，`ColLevel` 全部字段字面未变；原件在 `_scratch\DataLevel.before.lean`（9,242 B）。
- `src\...\DegreeSingleAdd.lean` 已是补丁版；原件在 `_scratch\DegreeSingleAdd.before.lean`。
- 分类 A/B/C 是对"错误性质"的判词，不改变 20 号已交付的任何数值；20 号 §6 关于"爆炸半径被低估"的定性判断，由第 2 节三行数据量化。
- 本文所有 BSD 结论取自 `C:\proj2\BSD\BSD_axiom_audit.md`（2026-10-06）与 `rank2_status.md`（2026-10-16），未重跑 `lake build BSD`。
