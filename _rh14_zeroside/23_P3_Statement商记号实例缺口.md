# P3：`Statement.lean:97` 商记号实例缺口的清理解剖

> 日期：2026-11-27　位置：`F:\F\BSD_GRH_RH\RH_14\lean\src\Formalism\GaloisCohomology\Statement.lean`　工具链：Lean v4.33.1

## 1　结论

`Formalism.GaloisCohomology.Statement` 从 `:97:25` 的 `HasQuotient` 实例缺口修到 **EXIT=0**，`Statement.olean` = 779,984 B，用时 39.2 s。同目录四个下游 `StatementAlg`、`StatementLoc`、`LocalTateDualityK`、`LdataNonempty` 全部 **EXIT=0**。

内容零改动：`Sha`、`shaLen`、`Sha2Zl`、`PTShaAt`、`TateLocalDualityH2Hypothesis` 的陈述一字未动，改的只是"让 Lean 认得这个商"。

## 2　缺口长什么样

原始报错：

```
Statement.lean:97:25: failed to synthesize instance of type class
  HasQuotient ((v : ↥D.S) → H2 (zlTw D (e + 1)).comp (locFam D.S D.A v))
    (Submodule ℤ_[l] ((v : ↥D.S) → H2 …))
```

注意它落在 `PTCokerAt` 的 `⧸` 上，**不在 `Sha` 定义本身**（`:75`/`:82` 本来就能编）。所以 21 号 §7 的判词要保持不变：`Sha` 是可用资产，坏的是 `PTCokerAt` 这一行记账。

## 3　三层排除：缺的到底是谁

孤立报错无法定性，只能把 `HasQuotient` 的三个前提逐个拆开测：

| 目标 | 单独用 `inferInstance` 测 | 结论 |
| --- | --- | --- |
| `Ring ℤ_[l]` / `CommRing ℤ_[l]` | 通过 | 环结构无问题 |
| `∀ v, AddCommGroup (H2 …)`（逐纤维） | 通过 | 纤维结构无问题 |
| `AddCommGroup (LocH2 D e)`（Pi 型） | 通过 | Pi 的加法群可合成 |
| `Module ℤ_[l] (LocH2 D e)`（Pi 型） | 通过 | Pi 的模结构可合成 |
| 一般 `M`（带 `[AddCommGroup M] [Module ℤ_[l] M]` 局部假设）的 `HasQuotient` | 通过 | 实例本身没问题 |
| **`HasQuotient (LocH2 D e) (Submodule ℤ_[l] (LocH2 D e))`** | **失败** | 只有"整条链一起走"时才塌 |

六行合起来的判词：**数学前提全都在，塌的是实例搜索的合成深度**。`Submodule.hasQuotient` 要 `[Ring R] [AddCommGroup M] [Module R M]`，而这里的 `M` 是 Pi 型，`AddCommGroup`/`Module` 必须经 `Pi.addCommGroup` → 逐纤维 `H2 (ρ v)` → 展开跨模块 `abbrev` → 商类型实例，这条链在"被当作子目标搜索"时的可见性与"被当作主目标搜索"不同（主目标可用默认透明度，子目标只有 instances 透明度）。单独测通过、嵌进去失败，就是这个差别的指纹。

## 4　修法：把中间类落成 def，再 `letI` 注入

语义等价的四处改动：

**（i）给商一个有名载体。** 新增

```
abbrev LocH2 (D : LData F Ω l) (e : ℤ) : Type :=
  ∀ v : D.S, H2 ((zlTw D (e + 1)).comp (locFam D.S D.A v))
```

**（ii）`localH2` 的余域改写为 `LocH2 D e`**（定义不变，仍是 `LinearMap.pi fun v => resH2 …`），并新增

```
def locH2Range (D : LData F Ω l) (e : ℤ) : Submodule ℤ_[l] (LocH2 D e) :=
  LinearMap.range (localH2 D e)
```

**（iii）把两个结构显式落成 def**（`@[instance_reducible]`，消除"class 型 def 半可约"告警）：

```
@[instance_reducible] def locH2AddCommGroup … : AddCommGroup (LocH2 D e) := inferInstance
@[instance_reducible] def locH2Module … : Module ℤ_[l] (LocH2 D e) := inferInstance
```

**（iv）在 `PTCokerAt` 体内一次性注入三件**：

```
def PTCokerAt (D : LData F Ω l) (e : ℤ) : Prop :=
  PTCase F l →
    letI := locH2AddCommGroup D e
    letI := locH2Module D e
    letI : HasQuotient (LocH2 D e) (Submodule ℤ_[l] (LocH2 D e)) :=
      ⟨fun q => Quotient q.quotientRel⟩
    Module.length ℤ_[l] (LocH2 D e ⧸ locH2Range D e) =
      Module.length ℤ_[l] (H0 (qzTw D e))
```

`⟨fun q => Quotient q.quotientRel⟩` 就是 mathlib `Submodule.hasQuotient` 的本体，只是这次是**手递**而不是让它去搜。

## 5　回执

| 文件 | EXIT | 用时 | olean |
| --- | --- | --- | --- |
| `Statement.lean` | 0 | 39.2 s | 779,984 B |
| `StatementAlg.lean` | 0 | — | — |
| `StatementLoc.lean` | 0 | — | — |
| `LocalTateDualityK.lean` | 0 | — | — |
| `LdataNonempty.lean` | 0 | — | — |

其余直接 `import` 本文件的 32 个下游（`Development\…\InertiaEigenvalues\*`、`BlockTheory\TorsionBlocks\*` 等）在本机多因自身依赖的 olean 从未构建而无法逐个证成，报的是 `object file … does not exist`，与本次修改无关。

## 6　诚实账：这一修在 RH 侧是 0

20 号归因表里本文件的记录是 `rc: 1, n: 0, casc: []`——**平死，级联为零**。也就是说：

- 它不是 20 号那 56 个失败里的级联源；
- 修它解锁的下游文件数为 **0**（`_reach.py` 早先的实测与此一致）。

那 P3 的收益在哪？两条，且都不是"多证了一个定理"：

1. 镜像库里少一个**假错**。它的存在会让任何"闭包健康度"统计把 `Formalism\GaloisCohomology` 整块算进红区，而实际上 `Sha`、`shaLen`、`Sha2Zl` 一直是好的。
2. `Statement.lean` 现在可编，`Sha` 那一层才真正可引用。BSD 的 Sha 资产就落在这份文件里（`:75 Sha`、`:78 shaLen`、`:82 Sha2Zl`、`:101 PTShaAt`、`:114 TateLocalDualityH2Hypothesis`），此前是"看得见、拿不动"。

## 7　误差分类扩一类（D 类）

20 号的三分类（A 预算不足 / B 局部改写 / C 归约发散）不足以覆盖这一类。补第四类：

| 类 | 指纹 | 识别法 | 解法 |
| --- | --- | --- | --- |
| **D 实例搜索塌陷** | 报错目标本身是 `HasQuotient` / `Module` 这类结构类；把该目标单独拎出来用 `example … := inferInstance` 测，**通过** | 主目标通过、子目标失败，说明差在合成深度与透明度，不在数学 | 把中间结构落成 `def` / `abbrev`，用 `letI` 在定义体内注入；**不改陈述** |

D 类的判别价值在于：它最容易被误当成"这条数学路线不行"。20 号那批里若用 A/B/C 的直觉去处理它，会一直在 `⧸` 的写法上打转。

## 8　回滚与余项

- 回滚：`src\Formalism\GaloisCohomology\_Statement.before.lean.bak`（8427 B，改动前原件）。
- 余项：`DataLevel:137`（已用 `set_option synthInstance.maxHeartbeats 100000` 修）、`DegreeSingleAdd:121`（12 行改写已落）、`NegOneNeOneUnitsZmodFour.lean:154 eGamE`（四次实验全超时，归约发散，**仍未修**，53 个级联仍全红）。

## 9　下一步

回 BSD 主线剥 `rank_389a1` 环债：把 `sha_p_descent_order` 的 `K` 依赖剥到只剩 $\mathbb{Q}$ 上的 $p$-rank，使 `Sha11_389` 能自证 rank 而不吃 `EulerSystem.Rank` 的 axiom。这层清了，G5（秩 2 显式常数）才有分母可用。
