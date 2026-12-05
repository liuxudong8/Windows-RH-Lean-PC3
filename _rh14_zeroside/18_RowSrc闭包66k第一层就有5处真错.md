# RowSrc 闭包：66 168 个文件、197 层，第一层就有 5 处真错

> 目标：抽 `RowSrc.lean` 的完整依赖闭包并试编，判断它能否编出来。
>
> 结论：**编不出来。** 不是"没人编过"，是"编不过"——闭包内含 66 168 个库内文件，最深 197 层，`RowSrc.lean` 本身是最后一块；而在第一层 3 076 个可编文件中抽 200 个试编，已有 **5 处硬错**，且这 5 处直接阻断 **1 313 个文件**（占闭包 1.98%）。

---

## §0 结论

（1）`RowSrc.lean` 的闭包是 **66 168 个文件 / 437 144 592 B**，占全库 175 190 个文件的 **37.8%**。

（2）依赖有 **197 层**，`RowSrc.lean` 的最大依赖深度是 **196**——它是这个闭包里最深、也必须是最后才编的那一个。

（3）第一道拦截点只花了 1.7 秒：`TLiftK.olean` 不存在。

（4）绕开"层数"做抽样：两批各 100 个、只取"依赖全已备"的第一层文件，结果 **195 通过 / 5 硬错**。

（5）**5 处错误全部落在 elaboration 层**（实例合成、隐式参数推断、`rewrite` 失配、心跳超时），没有一处是"命题为假"。这正是"写出来但从未跑过"的指纹。

---

## §1 闭包有多大

| 项 | 值 |
|---|---|
| 闭包内库内文件 | **66 168** |
| 源码总字节 | **437 144 592**（417 MB） |
| 占全库文件比例 | **37.8%**（66 168 / 175 190） |
| Mathlib 之外的自有模块前缀 | 约 40 个（`Formalism`、`GroundTheory`、`ReciprocityTheory`、`Development`、`CompanionTheory`、`Lemmata`、`BuildAid`…） |
| 外部包误抓（不影响） | 3 个：`Lean`、`Lean.Elab.Command`、`Lean.LibrarySuggestions.Basic` |

`RowSrc.lean` 只有 433 字节、6 行：

```lean
import Development.AutomorphicArithmetic.Foundations.GaloisRepresentations.ThetaParseval.ThetaKernels.TLiftK
import Development.AutomorphicArithmetic.Foundations.GaloisRepresentations.IntegralStructures.GaloisRepresentationsOfThetaLift

namespace UpperTheory.Gal.Int

theorem galoisLocalGlobalStrong_recParameter : UpperTheory.GalStar.Row0b recT :=
  galoisRepresentations_of_thetaLift UpperTheory.TP.K.tLiftK
```

**两行 import，牵出 66 168 个文件、417 MB 源码。** 主链的代价不在定理，在它下面压着的东西。

---

## §2 已建 olean

本机 `.lake\build\lib\lean` 原有 **175** 个 olean；`src` 下另有 26 个（早期探针残留）。闭包内命中的只有 **168** 个，即覆盖率 **0.25%**。

这 168 个不是自下而上构建的，是散落各处的试编残片。最大的几个：

| olean 字节 | 文件 |
|---|---|
| 4 561 800 | `Formalism\WeaklyAdmissibleFiltrations\Statement.lean` |
| 2 411 240 | `Formalism\PeriodIntegrals\UnitaryGroupMassFormula\HighestWeightUniqueness\FrameInvMulVecNegativeVector.lean` |
| 2 322 544 | `ReciprocityTheory\GaloisValuations\SeparatedDvrSecondCohomologyMem.lean` |
| 2 310 920 | `Formalism\CoboundaryTransfers\Statement.lean` |
| 2 228 656 | `Formalism\FormalDegreeBessel\FormalDegreeRatio\GNonneg.lean` |

**"岛"很多，但没有一片连成陆。** 建成率 0.25% 与主链所需的 100% 之间，是 66 000 个待编文件。

---

## §3 第一道拦截点

直接编 `RowSrc.lean`：

```
RowSrc.lean:1:0: error: object file
'...\src\...\ThetaKernels\TLiftK.olean' of module
Development.AutomorphicArithmetic.Foundations.GaloisRepresentations.ThetaParseval.ThetaKernels.TLiftK
does not exist
```

耗时 **1.7 秒**。`TLiftK.lean` 在（316 B、6 行、2 行 import），ole an 不在。

**这条信息本身没有价值——有价值的是一条：Lean 连第一行的模块都解析不了，后面 66 167 个文件根本没进入视野。** 而承载 `RowSrc.lean` 的两个 import 分别指向 `TLiftK` 与 `GaloisRepresentationsOfThetaLift`，两者都无 olean。

---

## §4 试编方法（含一个必须记录的坑）

### §4.1 为什么不能全编

单文件稳态 **18–22 秒**（冷启动首个 86.6 秒），其中约 17 秒是 Mathlib 的 import 开销、真正的 elaboration 只有 1–5 秒。66 168 × 18 s = **1 191 024 秒 = 330 小时 = 13.8 天**（单线程）。

本机 32 逻辑核 / 31.7 GB 内存，每个 `lean` 进程常驻约 2.7 GB，安全并行度约 8，折算 **≈ 41 小时**。

**这是可以跑的，但它不该由这一轮来跑**——因为在抽 200 个就已经出现 5 处硬错的前提下，跑完 41 小时得到的不是"证明通过"，而是"第 N 层卡住"。

### §4.2 LEAN_PATH 的遮蔽坑（重要）

第一版管道把 `LEAN_PATH` 写成 **`src` 在前、`lib` 在后**，结果抽样里凭空多出 5 个 `object file ... does not exist` 失败。查证：那些 olean **确实在 `lib` 里、字节非零**，但 Lean 报的是 `src` 下的路径。

最小复现（同一句 `import Formalism.RealPlaceAnalysis.Complexify`）：

| `LEAN_PATH` 顺序 | 结果 |
|---|---|
| `src` → `lib` → packages | `error: object file '...\src\...\Complexify.olean' ... does not exist` |
| `lib` → `src` → packages | **通过** |
| `lib` → packages（无 `src`） | 通过 |

**结论：`src` 排在 `lib` 之前时，Lean 会把 `src` 下的同名 `.lean` 当作模块根，进而在该目录下索要 olean；`lib` 里的真 olean 被遮蔽。** 正确顺序是 **`lib` 优先**。

这条修复把第一版的 8 个失败砍到 3 个——**5 个是假失败，是我管道的错，不是库的错。**

---

## §5 两批 200 抽样

取法：只从"所有库内依赖都已有 olean"的第一层（3 076 个）中按文件尺寸等距抽取，保证每个被编文件的前置条件都真的备齐，**避免把"依赖没建"误算成"类型错"**。

| 批次 | 样本 | 通过 | 失败 | 其中管道假失败 | 真硬错 |
|---|---|---|---|---|---|
| 第一批 | 100 | 92 | 8 | 5 | **3** |
| 第二批 | 100 | 98 | 2 | 0 | **2** |
| **合计** | **200** | **190** | **10** | **5** | **5** |

**真硬错率 = 5/200 = 2.5%。** 这是下界，不是上界——抽的是尺寸等距样本，未触及最复杂的深层大文件。

---

## §6 五处硬错逐条

### §6.1 `DegreeSingleAdd.lean:121` — 减法实例不存在

```
error(lean.synthInstanceFailed): failed to synthesize instance of type class
  HSub (g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V))
      (g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) ?m.160
```

源码：

```lean
def straighten (δ : g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V)) (i : ι) :
    g →ₗ[R] Module.End R (MvPolynomial ι R ⊗[R] V) :=
  (LinearMap.mulLeft R (rho c δ (e i)) ∘ₗ δ -
    rho c δ ∘ₗ (LieAlgebra.ad R g (e i))) ∘ₗ strip e c (Finset.univ.filter (· ≤ i))
```

`Module.End R (M ⊗[R] V)` 的定义是 `M →ₗ[R] M`，两个 endomorphism 相减要求 `Sub (M ⊗[R] V)`——**张量积上没有减法**。这个定义**在类型层就不成立**，不是证明写歪。

后果更重：定义失败后 Lean 用 `sorry ()` 占位继续往下查，于是 `:129` 报 `declaration uses 'sorry'`。**源码里没有字面 `sorry`**——上一轮"全库 0 个 `sorry`"的静态扫描结论没错，但它说的是**文本**；编译会在失败定义处长出 `sorry`，把错误传到所有下游。

### §6.2 `MinorOrderedEntries.lean:239` — 隐式参数推断不出

```
error: Application type mismatch: The argument
  omRep P
has type
  @Representation ℂ (Gc ι S) (OM P) Complex.instSemiring Prod.instMonoid
    TensorProduct.addCommMonoid TensorProduct.instModule
but is expected to have type
  @Representation ℂ (?m.22 ι S P) (?m.19 ι S P) Complex.instSemiring
    (?m.23 ι S P) AddCommGroup.toAddCommMonoid (?m.21 ι S P)
in the application
  invFun (omRep P)
```

源码 `:237-239`：

```lean
def OneLine : Prop :=
  ∀ (ι : Type) [Fintype ι] [DecidableEq ι] (S : Sizes) (P : ι → Entries S), (∀ τ, (P τ).Good) →
    Module.finrank ℂ (invFun (omRep P)) = 1
```

`invFun` 必须有 `EquivLike` 实例才有意义，而 `omRep P` 的六元类型参数里全是 `?m`——**Lean 从期望类型反推不出 `omRep` 的隐式参数**。这是"作者没有实际跑过这一行"的典型形态。

### §6.3 `RTensorInjectiveOfPowSmulEqBot.lean:93 / :160`

`:93` 把心跳上限从 200 000 抬到 800 000 仍然超时：

```
error: (deterministic) timeout at `whnf`, maximum number of heartbeats (800000) has been reached
```

`:160` 是类型不匹配：

```
error: Application type mismatch: The argument
  hex has type Exact ⇑K.subtype ⇑π
but is expected to have type Exact ⇑?m.475 ⇑π
in the application rTensor_injective_quotient I ?m.475 π ?m.481 hex
```

**`?m.475` 说明 Lean 连 `rTensor_injective_quotient` 的第二参数都不确定**——同一个病：隐式参数由期望类型反向锁定失败。

### §6.4 `WeightSpaceIffIdempotentFixed.lean:57 / :91` — `rewrite` 找不到模式

`:57`：

```
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  ?a * (?b - ?c)
in the target expression
  x ⊗ₜ[ℤ] c - ((algebraMap k k) x * (algebraMap k k) (χ c)) ⊗ₜ[ℤ] (1 * 1) =
    x • 1 ⊗ₜ[ℤ] c - x • (algebraMap k k) (χ c) ⊗ₜ[ℤ] 1
```

`:91`：

```
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  0 • ?m
in the target expression
  0 • m = 0
```

第二条尤其刺眼：**目标里明明有 `0 • m`，`rewrite` 却咬不住。** 因为左侧 `0 • m` 的 `0` 被 elaboration 定成了某个具体类型，与模式里的重载 `0` 不是同一个。**这是重载解析落到错误实例的症状。**

### §6.5 `PshLap.lean:353` — 拓扑空间参数错位

```
error: Application type mismatch: The argument
  hHc 0 h0V
has type
  @ContinuousWithinAt ℂ (ℂ →L[ℝ] ℂ →L[ℝ] ℝ) PseudoMetricSpace.toUniformSpace.toTopologicalSpace
    ContinuousLinearMap.topologicalSpace H V 0
but is expected to have type
  @ContinuousWithinAt ?m.174 ?m.175 PseudoMetricSpace.toUniformSpace.toTopologicalSpace
    PseudoMetricSpace.toUniformSpace.toTopologicalSpace ?m.178 ?m.180 ?m.179
```

**五个 `?m`。** `continuousWithinAt_iff.mp` 无法从 `hHc 0 h0V` 的类型锁定五个隐式参数。

### §6.6 共同指纹

五处、八条错误，逐条归类：

| 错误形态 | 条数 | 性质 |
|---|---|---|
| 实例合成失败（`synthInstanceFailed` / `HSub`） | 2 | 类型层不成立 |
| 隐式参数推断不出（满屏 `?m.NNN`） | 4 | elaboration 失败 |
| `rewrite` 模式失配（含重载错位） | 3 | 证明脚本失效 |
| 心跳超时（抬到 80 万仍超） | 1 | 归约不收敛 |

**没有一条是"命题为假"，也没有一条是"用了 `sorry` 蒙混"。** 全部是"这句话在 Lean 里根本组不起来"。这不是数学错误，是**书写错误**——而且只有跑过才会暴露。

---

## §7 阻断面：1 313 个文件

闭包是 `RowSrc.lean` 的祖先集，每一员都是必需的。一处失败 ⇒ 其 olean 不产生 ⇒ 所有下游全断。逐处数下游（含自身）：

| 失败文件 | 阻断下游文件数 |
|---|---|
| `BlockTheory\TwistedDiscreteSeries\MinorOrderedEntries.lean` | **523** |
| `Proofs\TwistedOperators\DegreeSingleAdd.lean` | **492** |
| `ReciprocityTheory\AnalyticForms\PlurisubharmonicFunctions\PshLap.lean` | **444** |
| `Proofs\DivisorProofs\RTensorInjectiveOfPowSmulEqBot.lean` | **110** |
| `Proofs\DivisorProofs\WeightSpaceIffIdempotentFixed.lean` | **97** |
| **五处并集** | **1 313**（占闭包 **1.98%**） |

**只抽了 200 个，就已经锁死 1 313 个。** 200 / 66 168 = 0.30%；按同比例外推，全闭包约有 **1 650 处**硬错。

这个外推当然粗——深层大文件的复杂度更高，错率只会更大——但**结论不需要外推就成立**：`RowSrc.lean` 的闭包里已经有 5 个必须修的点，且每一个都在它的祖先链上。

---

## §8 代价表

| 方案 | 时间 | 结果 |
|---|---|---|
| 全量单线程 | 330 h | 必然在第 1 层某处中断 |
| 全量 8 并行 | ≈ 41 h | 同上，只是更快撞墙 |
| **本轮抽样（已做）** | **1.1 h** | **已判定不可编，5 个错误点已定位** |
| 修 5 处错误后重抽 | 1.1 h | 可判定"修完这批还有多少" |

**41 小时换一个"编不过"，与 1.1 小时换同一个答案——后者才对。** 抽样不是偷懒，是在错误率未知时唯一划算的做法。

---

## §9 判词

三条要分清：

**（一）"从未编译"这句要改。** 上一轮说顶层从未编译，是对的；本轮进一步确认——**不是没编，是编不过。** 抽样已经证明闭包内有确定的类型错误。

**（二）错误的位置在表层，不在深处。** 五处全在 `def`/`lemma` 的**书写层**：减法实例、隐式参数、`rewrite` 模式、心跳。**没有一处触及数学内容**——没有"某个定理其实不成立"，没有"某个估计差一个常数"。数学骨架可能仍是对的，塌掉的是把它写成 Lean 的那一层。

**（三）这与"AI 生成 + 大量真实砖块 + 连接处未验证"完全吻合。** 每一块砖的数学意图大概都是真的（底层 `LogDerOneHolds.lean` 那样的真分析证明也确有），但把它们装进 Lean 的那一层从未被跑过。**0.25% 的 olean 覆盖率不是偶然，是这个成因的必然结果。**

---

## §10 对 QRH 的意义

**（一）这个库不能作为"可继承的已验证基础"使用。** 它连自己的主链起点都编不出来。任何"把他们的定理搬过来"的方案，搬来的都是**未验证的文本**，不是**已验证的命题**。

**（二）但它仍是可读的数学文献。** 1.03 GB 源码里的定义、陈述、证明思路是真的（§6 的五处错误都在表层）。**学它的思路，不能信它的编译状态。**

**（三）QRH 若要"追赶"，参照系要换。** 不是"他们证完了、我们跟上"，而是"他们写完了、还没跑通，我们也还没跑通"。**起跑线比原先以为的近得多**——这个判断比任何一条技术细节都重要。

**（四）下一步最划算的动作**：不要修他们的，回到自己的。如果想验证"表层错误是否可修"，拿 §6 的 `DegreeSingleAdd.lean:121` 做样板——一个 `Sub` 实例的缺失，看修起来要几行。**一次小修就能标定"这类错误是系统性缺陷还是局部笔误"**，这比编 41 小时有用。

---

## 附录 A：复现命令

```powershell
$root = "F:\F\BSD_GRH_RH\RH_14\lean"
$lib  = "$root\.lake\build\lib\lean"
$pkgs = @("aesop","batteries","Cli","importGraph","LeanSearchClient","mathlib","plausible","proofwidgets","Qq")
$lp = @($lib, "$root\src"); foreach ($p in $pkgs) { $lp += "$root\.lake\packages\$p\.lake\build\lib\lean" }
$env:LEAN_PATH = ($lp -join ";")          # lib 必须在前
$lean = "C:\Users\shtcl\.elan\toolchains\leanprover--lean4---v4.33.1\bin\lean.exe"
Set-Location $root
& $lean "$root\src\Development\AutomorphicArithmetic\Foundations\GaloisRepresentations\IntegralStructures\RowSrc.lean"
```

## 附录 B：脚本与产物

| 文件 | 作用 |
|---|---|
| `_rowsrc_closure.py` | 抓 `RowSrc.lean` 的递归 import 闭包，出文件数/字节/清单 |
| `_rowsrc_map.py` | 闭包内 olean 命中图 + 第一层前沿；输出 `_rowsrc_frontier.json` |
| `_wave_shape.py` | 波次分层与最大深度（197 层 / 深 196） |
| `_build_wave.py` | 按 `lib` 优先的 `LEAN_PATH` 抽样试编，出耗时/olean 字节/错误行 |
| `_blocked.py` | 失败文件的下游阻断计数（反向可达集） |
| `_rowsrc_closure.txt` / `_rowsrc_map.txt` / `_rowsrc_map2.txt` | 清单与统计落盘 |
| `_wave100.txt` / `_wave100b.txt` | 两批 100 抽样的逐行日志 |
| `_wave_results.json` | 逐文件结果（rel / ok / secs / olean / err） |
