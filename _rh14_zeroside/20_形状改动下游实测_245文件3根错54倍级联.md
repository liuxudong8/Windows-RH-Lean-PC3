# 20 · 形状改动的下游实测：245 个文件、3 个根错、1 : 54

考察对象：`F:\F\BSD_GRH_RH\RH_14\lean`，源码 175,190 个 `.lean`。
靶点：`src\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean:119` 的 `def straighten`，19 号已用 12 行改写使整份文件转绿。
本轮任务（用户指定 (a) 分支）：把补丁落到 `src` 原件，试编下游，测「改形状是否破下游」。

## 0 结论

1. 补丁已落到 `src` 原件，就地编译 **EXIT=0、105.1 秒、olean 2,198,048 字节**；`straighten`、`straighten_apply`、`step`、`step_zero` 四条的公理回执全为 `[propext, Classical.choice, Quot.sound]`。
2. 「下游 492 个里的代表样本」**一个都不存在**：492 个下游在当前状态下没有任何一个的依赖全齐；直接下游 `SymmetrisationInjective.lean` 的 8 条 import 里有 7 条没有 olean。
3. 于是改走整段建：抽 8 个子树的并集，实编 **245 个缺 olean 的文件，24.9 分钟，189 通过、56 失败**。
4. 56 个失败里 **只有 3 个是根错**（`NegOneNeOneUnitsZmodFour` / `GaloisCohomology\Statement` / `LocalRingCardinality\DataLevel`），其余 **53 个全是级联**，且 53 个全部由同一个根错 `NegOneNeOneUnitsZmodFour.lean` 连坐 —— **放大 1 : 54**。
5. **形状问题在三个独立层面闭合，且没有一条错误信息提到 `straighten` 或 `DegreeSingleAdd`**。直接下游仍停在 import 解析阶段，从未进入正文检查，因此「破下游」这件事在本轮既没发生、也不可能由这次改动造成。

## 1 补丁落地的实体回执

| 项目 | 值 | 说明 |
|---|---|---|
| 原件快照 | `_scratch\DegreeSingleAdd.before.lean` | 回滚依据 |
| 补丁来源 | `_scratch\DegreeSingleAdd9.lean` | 19 号最终通过版 |
| 落地位置 | `src\...\TwistedOperators\DegreeSingleAdd.lean` | 21,275 字节 |
| 落地后编译 | EXIT=0 / 105.1 秒 | 首编含冷缓存，比 scratch 的 22.4 秒慢 |
| 产出 olean | 2,198,048 字节 | `lib\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.olean` |
| 公理回执 | `[propext, Classical.choice, Quot.sound]` | 四条：`straighten` / `straighten_apply` / `step` / `step_zero` |
| 校验 | 旧式 `∘ₗ` 组合已消失、`map_smul'` 新块已到位 | 脚本内断言，双双通过 |

## 2 为什么「下游 492 里的代表样本」不存在

`DegreeSingleAdd.lean` 的下游共 492 个，直接 importer 只有 1 个：

| import 模块 | 有 olean | 备注 |
|---|---|---|
| `TwistedOperators.DegreeSingleAdd` | 是 | 本次刚编出 |
| `SharpRestriction.Divisibility.SchurIrreducible` | 否 | 子树 162 个未建 / 194 |
| `LocalToGlobal.BesselHermitianTheta.DefsReal` | 否 | 子树 241 / 284 |
| `TwistedOperators.SymbolCongr` | 否 | 子树 243 / 286 |
| `TwistedOperators.ProdXEqMonomial` | 否 | 子树 244 / 287 |
| `TwistedOperators.UgMemSpanListProd` | 否 | 244 / 287 |
| `TwistedOperators.ProdPLinIsHomogeneous` | 否 | 244 / 287 |
| `TwistedOperators.SymmetrisationEquivariant` | 否 | 244 / 287 |

结论：想编 `SymmetrisationInjective`，先得把这 7 条并集（248 个文件、1.9 MB、单线程约 1.24 小时）建出来。**修一处错误不会「解锁」任何可编样本，因为下游的阻塞点根本不在这一处。**

## 3 方法

1. 取 8 个子树的并集，去掉已有 olean 的，得 245 个待建文件。
2. 按拓扑分层：每一层只放「所有库内依赖都已建成」的文件，层内按体积降序。
3. 6 线程并行，每层用 `lean -o` 直写 `lib` 对应路径，`LEAN_PATH` 保持 **lib 优先**（18 号踩过的遮蔽坑）。
4. 记录每个文件的 rc、stderr、olean 字节数，落 `_down_fail.json`。
5. 失败按两类判读：报 `object file ... does not exist` 的是**级联**，其余是**根错**。

## 4 结果总账

| 指标 | 数值 |
|---|---|
| 实编文件 | 245 |
| 通过 | 189（77.1%） |
| 失败 | 56 |
| 根错 | 3（占实编 1.22%） |
| 级联 | 53 |
| 放大量 | 1 : 54 |
| 墙钟 | 24.9 分钟（6 线程） |
| 错误信息提及 `straighten` / `DegreeSingleAdd` | 0 条 |

## 5 三个根错

| 文件:行 | 报错要点 | 阻断面 |
|---|---|---|
| `TameInertiaTowers\CentralOrderTwo\NegOneNeOneUnitsZmodFour.lean:156` | `(deterministic) timeout at whnf`，默认心跳 200,000 用尽 | **53** |
| 同上 `:163`、`:310` | `Unknown identifier eGamE`，连锁引发 `:163:79` 的 `rewrite` 找不到目标 | （含在上面） |
| `GaloisCohomology\Statement.lean:97:25` | `synthInstanceFailed`：`HasQuotient (…) (Submodule ℤ_[l] (…))` 合成不出 | 0 |
| `LocalRingCardinality\DataLevel.lean:137:26` | `failed to synthesize HSMul ↥(intV E v) ↥(latS …)`，随后 `typeclass` 20,000 心跳超时 | 0 |

`DataLevel:137` 那一处值得单独看一眼：它要的是 `(A.T : intV E v) • x` 里的 `HSMul`，报错是先「合成不出」再「超时」，说明类型形状搜索本身就发散。这和 19 号靶点是同一族（实例合成缺口），但改的是 structure 字段的**陈述**而不是证明体，性质不同，本轮没动。

「阻断面 0」不等于「无害」：`DataLevel` 的缺 olean 确实出现在 `RhoDet…` 一带的报错文本里，只是因为那些文件在 import 行的更前面先撞上了别的缺失模块。下一节解释这个机制。

## 6 级联机制：Lean 只报第一个缺失 import

以 `RhoDetPrimeEqMuTildeMulChiPow.lean` 为例，它报的是 `DataHost.olean` 缺失，而不是它自己正文里的 `DataLevel:137` —— 因为 import 解析先于正文检查，而 import 解析只报第一个解析不到的模块。

由此得到三条可复用的判断：

1. **报错图是深度序的，不是宽度序的。** 一个文件只会暴露它最靠前的那个缺失依赖，其余全部隐藏。
2. **根错的真实爆炸半径被系统性低估。** 本轮只看得见 53，而 3 个根错里两个的阻断面显示为 0，只是因为它们的下游先被别的缺失模块挡住。
3. **所以「修一处解锁多少」不能用报错图直接算。** 要用依赖图算反向可达集，再乘上「该文件本身是否还有别的错」这个未知因子。

这与 18 号 §7 的阻断面 1,313 是同一种口径：那里的 1,313 是反向可达集上界，本轮实测给出了放大器的一个量级 —— **一个根错平均连坐约 18 个，最狠的一个连坐 53 个**。

## 7 直接下游为什么仍未验到

`SymmetrisationInjective.lean` 本轮确实编了，输出一行：

> `SymmetrisationInjective.lean:1:0: error: object file '…\SchurIrreducible.olean' of module Formalism.SharpRestriction.Divisibility.SchurIrreducible does not exist`

链条是 `NegOneNeOneUnitsZmodFour:156` → `FinalGroup` → `TowerFieldFoundations` → `FrobeniusOrbitsProofs\Galois` → `RealSubfieldLeCompositum` → `DataHost` → `RhoDet…` → `SchurIrreducible` → 它。

也就是说它**连 import 都没过，根本没进正文检查**。要真正把它编到绿，得先修掉那个 whnf 超时 —— 那是另一条线，不属于「形状」问题。这也是本轮必须承认的空缺：**下游实测止于「不是我们挡的」，没做到「我们的改动没破它」，后者是靠第 8 节的分析闭合的。**

## 8 形状问题的三重闭合

**(一) 接口逐字节不变。** 补丁只改 `:=` 之后的内容。原类型行

```
def straighten (δ : g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) (i : ι) :
    g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)
```

在 19 号补丁里（第 7 行）与落地后的 `src` 里（第 119–120 行）完全一致，只有 `:=` 被换成 `where` + 三个字段。导出的常量，其接口就是它的类型；接口不变，依赖它的文件看到的项完全相同。

**(二) 全库没有第二个文件按名用它。** 20 处 `straighten` 命中，除本文件 8 处外，其余是无关的 `exists_straightening` / `claimA_straightening`。直接下游真正消费的是 `mulLin`、`degLt`、`degLt_mono`、`zv`、`mulX` —— **一处 `straighten` 都没有**。

**(三) 唯一会展开它的证明仍通过。** `straighten_apply:133-138` 的证明是 `simp [straighten, sub_eq_add_neg]`，这是纯展开证，正是「改形状」唯一可能打中的机制。它**一字未改、EXIT=0**。同层的 `step`（`:143` 用到 `straighten`）与 `step_zero`（`simp [step, extend_zv]`，经 `step` 间接展开）也全部通过。

三条合起来：这次改动对下游**结构性不可见**。它不需要抽样，也不需要等 `SchurIrreducible` 修好。

## 9 对 18 号数字的修正

18 号给的是抽样口径（200 个样本，真硬错率 2.5%，下界）。本轮是**稠密口径**：同一个连通区里逐文件实编，根错率 **1.22%（3/245）**。

两个数字不冲突，含义不同：

1. 抽样按尺寸等距取，偏向大文件；稠密区偏在一个目录丛里，错误成簇时抽样会高估全局率 —— 本轮恰好印证了 18 号「错误成簇」那条水分判断。
2. 抽样只能估「错多少」，稠密实测才能量「一个错挡多少」：**1 : 54**。这个比值不是抽样能给的。

因此对全闭包 66,168 个文件的外推要分两段：根错总量按 1.2% 约 800 处（不是 1,654），但**有效工作量要乘上连坐因子**。金字塔越往下越陡，越靠 197 层深度的文件，单个根错的连坐越大。

## 10 现场状态与回滚

- `src\...\DegreeSingleAdd.lean` 现在是补丁版（21,275 字节），已产 olean。
- 本轮另外落下 189 个 olean，`lib` 内总数量从约 377 增到约 566。
- 回滚：把 `_scratch\DegreeSingleAdd.before.lean` 覆盖回去，或对 `19_补丁_DegreeSingleAdd.diff` 反打。
- 探针与编译残留全在 `F:\...\lean\_scratch` 与 `lib`，未迁回 `C:\proj2`（遵前令）。

## 附录 A 53 个级联全表

| # | 文件 | 首个缺失模块 |
|---|---|---|

| 1 | `ProdPLinIsHomogeneous.lean` | `Formalism.SharpRestriction.Divisibility.SchurIrreducible` |
| 2 | `ProdXEqMonomial.lean` | `Formalism.SharpRestriction.Divisibility.SchurIrreducible` |
| 3 | `SymbolCongr.lean` | `Formalism.SharpRestriction.Divisibility.SchurIrreducible` |
| 4 | `SymmetrisationEquivariant.lean` | `Formalism.SharpRestriction.Divisibility.SchurIrreducible` |
| 5 | `SymmetrisationInjective.lean` | `Formalism.SharpRestriction.Divisibility.SchurIrreducible` |
| 6 | `UgMemSpanListProd.lean` | `Formalism.SharpRestriction.Divisibility.SchurIrreducible` |
| 7 | `ConjReal.lean` | `Formalism.TameInertiaTowers.TowerFieldFoundations` |
| 8 | `FrobMulInertia.lean` | `Formalism.TameInertiaTowers.TowerFieldFoundations` |
| 9 | `Galois.lean` | `Formalism.TameInertiaTowers.TowerFieldFoundations` |
| 10 | `RealSubfieldLeCompositum.lean` | `Formalism.FrobeniusOrbits.FrobeniusOrbitsProofs.Galois` |
| 11 | `DataAmbForm.lean` | `Formalism.LocalRingCardinality.PrincipalHermitianLattice` |
| 12 | `DataBu.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 13 | `DataDIV.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 14 | `DataDIVDefs.lean` | `Formalism.LocalRingCardinality.DataDIV` |
| 15 | `DataErr.lean` | `Formalism.LocalRingCardinality.DataDIVDefs` |
| 16 | `DataExtra.lean` | `Formalism.LocalRingCardinality.DataLevelD` |
| 17 | `DataForced.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 18 | `DataForms.lean` | `Formalism.LocalRingCardinality.DataHost` |
| 19 | `DataGatTies.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 20 | `DataHost.lean` | `Formalism.FrobeniusOrbits.RealSubfieldLeCompositum` |
| 21 | `DataIdx.lean` | `Formalism.LocalRingCardinality.DataDIV` |
| 22 | `DataJet.lean` | `Formalism.LocalRingCardinality.DataHost` |
| 23 | `DataKap.lean` | `Formalism.LocalRingCardinality.DataDIV` |
| 24 | `DataKerI.lean` | `Formalism.LocalRingCardinality.DataKerP` |
| 25 | `DataKerP.lean` | `Formalism.LocalRingCardinality.DataGatTies` |
| 26 | `DataLatDefs.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 27 | `DataLevelD.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 28 | `DataNChTie.lean` | `Formalism.LocalRingCardinality.DataNChoice` |
| 29 | `DataNChoice.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 30 | `DataParams.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 31 | `DataParamsS.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 32 | `DataParamsT.lean` | `Formalism.LocalRingCardinality.DataParams` |
| 33 | `DataParams₂.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 34 | `DataTheta.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 35 | `DataTies.lean` | `Formalism.LocalRingCardinality.DataParamsS` |
| 36 | `KernelPlaceMeanBound.lean` | `Formalism.LocalRingCardinality.DataKap` |
| 37 | `PrincipalHermitianLattice.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 38 | `RhoDetPrimeEqMuTildeMulChiPow.lean` | `Formalism.LocalRingCardinality.DataHost` |
| 39 | `DefsReal.lean` | `Formalism.LocalToGlobal.BesselHermitianTheta.IsAutFunDef` |
| 40 | `IsAutFunDef.lean` | `Formalism.LocalRingCardinality.DataTheta` |
| 41 | `RelevantZeroGramTerms.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 42 | `DFam.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 43 | `SchurIrreducible.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 44 | `ElevenLe.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 45 | `FamCore.lean` | `Formalism.SharpRestriction.DFam` |
| 46 | `GapAtLeast.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 47 | `StandardLattice.lean` | `Formalism.LocalRingCardinality.RhoDetPrimeEqMuTildeMulChiPow` |
| 48 | `DefsInst.lean` | `Formalism.SharpRestriction.GrowthBounds.IsResidueClassZero` |
| 49 | `IsResidueClassZero.lean` | `Formalism.LocalRingCardinality.DataParams₂` |
| 50 | `DataN.lean` | `Formalism.LocalRingCardinality.DataHost` |
| 51 | `ParConsts.lean` | `Formalism.SharpRestriction.FamCore` |
| 52 | `FinalGroup.lean` | `Formalism.TameInertiaTowers.CentralOrderTwo.NegOneNeOneUnitsZmodFour` |
| 53 | `TowerFieldFoundations.lean` | `Formalism.TameInertiaTowers.FinalGroup` |

## 附录 B 复现

```
$root = "F:\F\BSD_GRH_RH\RH_14\lean"
# 1) 落补丁
python C:\proj2\_rh14_zeroside\_apply_patch.py
# 2) 就地编译靶点
lean -o "$root\.lake\build\lib\lean\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.olean" `
     "$root\src\Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
# 3) 量下游规模与实编
python C:\proj2\_rh14_zeroside\_downstream.py      # 492 / 可编 0
python C:\proj2\_rh14_zeroside\_sib_depth.py       # 8 个子树各自未建数
python C:\proj2\_rh14_zeroside\_build_down.py      # 245 实编（6 线程）
python C:\proj2\_rh14_zeroside\_classify_down.py   # 根错 / 级联分类
python C:\proj2\_rh14_zeroside\_reach.py           # 每个根错的反向可达
```

`LEAN_PATH` 顺序：`lib` → `src` → 9 个 packages，**lib 必须在前**。
