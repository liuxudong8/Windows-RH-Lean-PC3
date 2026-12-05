# `HCParam` 十三个字段核查：能不能把 `m` 绑上

按 09 号判据查 `HCParam`（`Formalism/LocalRingCardinality/Params.lean:50-69`）全部字段，找 `Fintype.card`。

**结论：一个都没有。** 但顺着 `Ranks extends Formalism.HC.Frame` 往上摸，摸到了三层对比——`n` 有定义级绑定、`f` 有双绑定、`m` 零绑定。**这不是"不能绑"，是"这一层没绑"。** 同时我按唯一自然的方式把 `m` 绑上去了，编译验证通过，结果是**空绑定**：`m` 被改写成自己象集的基数，数值一点没动。真正的缺口在下游：`b` 没有上端界。

## 0 三条结论

1. `HCParam` **13 个字段，0 个 `Fintype.card`**，`m`、`k` 只是序列长度。
2. 但 `b`、`e` 是**整数格点**：`b 0 < b 1 < … < b (m-1)`，间距 ≥ `(t+3)/2`。由此 `b` 的整值化是单射（已证），于是
$$m \;=\; \left|\,\operatorname{im}(b^{\mathbb{Z}})\,\right|$$
3. **这条绑定是空的**，它只把 `m` 重写成"自己的象集大小"。要让 `m` 有数值，必须给 `b` 的**跨度上界**，而 `HCParam` 只给了下界：`u_last_gt : -b 0 < u(k-1)`。**上端无界，所以 `m` 无界（除 `3m < t`）。**

## 1 十三个字段逐条

| # | 字段 | 行 | 类型 | 基数绑定 |
| --- | --- | --- | --- | --- |
| 1 | `u` | 51 | `Fin R.k → ℚ` | 无（`k` 自由） |
| 2 | `v` | 52 | `Fin (R.k - 1) → ℚ` | 无 |
| 3 | `b` | 53 | `Fin R.m → ℚ` | **无** |
| 4 | `e` | 54 | `Fin R.m → ℚ` | **无** |
| 5 | `u_gt_v` | 56 | `v i < u i` | — 不等式 |
| 6 | `v_gt_u` | 57 | `u (i+1) > v i` | — 不等式 |
| 7 | `u_last_gt` | 59 | `-b 0 < u (k-1)` | — 只给 `b` 的下界 |
| 8 | `gap_be` | 61 | `e j - b j ≥ (t+3)/2` | — 间距 |
| 9 | `gap_eb` | 63 | `b (j+1) - e j ≥ (t+3)/2` | — 间距 |
| 10 | `e_int` | 65 | `e j ∈ ℤ` | — 整性 |
| 11 | `u_half` | 67 | `u i ∈ ℤ + 1/2` | — 半整性 |
| 12 | `v_int` | 68 | `v i ∈ ℤ` | — 整性 |
| 13 | `b_int` | 69 | `b j ∈ ℤ` | — 整性 |

**零个 `Fintype.card`，零个 `≃`。** `k`、`m` 从头到尾只是 `Fin` 的长度参数。

## 2 三层对比：为什么 `n`、`f` 能绑，`m` 不能

往上两跳才看到全貌。

**第一跳**：`Ranks extends Formalism.HC.Frame`（`Params.lean:6`）。

**第二跳**：`Frame`（`ZsmulGeneratorEqZeroOfProjection.lean:10-23`）：

```lean
def Idx (n : ℕ) : Type := Fin n
instance (n : ℕ) : Fintype (Idx n) := inferInstanceAs (Fintype (Fin n))

structure Frame where
  e : ℕ
  ord : ℕ
  grp : AddCommGroup (Idx ord)
  h0 : Idx ord →+ Additive (HGrp e)
  projection_surjective_field : Function.Surjective h0
  gen0 : Idx ord
  zsmul_generator_eq_zero_of_projection : …
```

**`Idx n` 就是 `Fin n`，定义相等。** 所以 `ord` 有定义级的基数绑定：`|Idx ord| = ord`。而 `Ranks.n := R.ord`（`:28`）——`n` 是结构量，证据链闭合。

**第三跳**：`f := 2 * R.n`（`:30`）。`f` 的绑定不在 `Ranks` 里，而在**每一条用到它的定理的假设表里**：

```lean
(w : H → Fin m → E0 × H → ℝ) (eT : Top ≃ TT) (eP : Fin f ≃ PhiSet (H := H))
```

（`SChain.lean:28`、`:65`、`:143`、`:157`、`:173`、`:182`、`:193`、`:211`；`GrowthBoundGivesRiemannHypothesis.lean:149`；`FixedEpsilonConcreteGrowthBound.lean:29` —— 共 10 处，形态一致。）

于是三层齐了：

| 量 | 定义 | 绑定 | 形态 |
| --- | --- | --- | --- |
| `n` | `R.ord` | `Idx n := Fin n` | **结构内**，定义相等 |
| `f` | `2 * R.n` | `eP : Fin f ≃ PhiSet` | **假设表**，要求调用者交出 |
| `m` | 裸字段 | 无 | **连要求都没有** |

**注意这个差别：`n` 的绑定写在库里，`f` 的绑定不写在库里、而是写在定理的假设里——库对 `f` 至少"要求了"一个等价，对 `m` 连要求都没有。** `w : H → Fin m → E0 × H → ℝ` 里 `m` 只是第二个 `Fin` 的长度，全库没有任何一处出现 `Fin m ≃ 某集合`。

## 3 唯一能绑的方式，以及它为什么是空绑定

`HCParam` 给不了 `Fintype.card`，但给了整性格点。取 `b_int` 的见证：

```lean
noncomputable def bZ (P : MiniParam m t) (j : Fin m) : ℤ := (P.b_int j).choose
```

由 `gap_be` + `gap_eb` 相加得

$$b_{j+1} - b_j \;\ge\; t + 3 \;>\; 0$$

所以相邻严格递增，链式传递后 `bZ` 单射。于是：

```lean
theorem m_eq_card (P : MiniParam m t) :
    (Finset.univ.image (bZ P)).card = m
```

**这条成立，而且干净。但它什么都没证明。** 它把 `m` 说成"m 个整数的象集大小"——同义反复。要让 `m` 变成有数值的量，需要

$$m \;\le\; \frac{\operatorname{span}(b)}{t+3} + \frac{1}{2}$$

而 `span(b) = b_{m-1} - b_0` **在库里没有上界**。

## 4 格点密度：这条界长什么样

`ProbeMFromHC.lean` 里已证：

```lean
theorem gap_accum (f : ℕ → ℤ) {d : ℝ} (hgap : ∀ j, d ≤ f (j+1) - f j) (n : ℕ) :
    (n : ℝ) * d ≤ (f n : ℝ) - (f 0 : ℝ)

theorem m_le_of_grid {t S : ℝ} (ht : 0 ≤ t) (m : ℕ) (hm1 : 1 ≤ m)
    (f : ℕ → ℤ) (hgap : ∀ j, (t+3)/2 ≤ f (j+1) - f j)
    (hspan : f (2*m-1) - f 0 ≤ S) :
    (m : ℝ) ≤ S / (t + 3) + 1 / 2
```

即：`2m` 个整数、最小间距 `(t+3)/2`、跨度不超过 `S`，则 `m ≤ S/(t+3) + 1/2`。

**这两条砖都在，缺的只是 `S`。**

## 5 缺的到底是什么

`m` 在结构层能拿到的全部约束（`Ranks:13-22`）：

```
2 ≤ m,  m + 3 ≤ k,  k + m - 1 + 5 ≤ t,  3*m < t,  m ≤ 2*ord,  2*ord ≤ k,  m² ≤ k + m*(t+1)
```

整理即 `2 ≤ m < t/3`。**`m` 与总 rank `t` 同阶，而 `t` 与尺度 `x` 毫无关系**——`Ranks` 结构里根本没有 `x` 字段。

所以把 `m` 绑到 `√x` 这条路上有两个独立的断点：

1. **`span(b)` 没有上界**——格点密度只能给"m ≤ span/gap"，`span` 无界则无输出；
2. **`t` 与 `x` 没有连接**——即使把 `m` 绑到 `t`，`t ~ √x` 也得另有来源。

**这两个断点都不在 `HypsAlt` 里，都在 `Ranks` 及其上游。**

## 6 候选补口（均未核，含一条我自己的误判）

我上一轮在会议记录里给过两个候选。**核实后第一个是错的，必须撤回。**

**撤回项：`SizesA` 的 `b' * X' ≤ x * b`。** 我 Grep `b'.*X'` 得到 15 处，全部落在 `BranchSandwichDivisors/`、`LocalToGlobal/LatticeGeometry/` 等目录，那里的 `b'` 是 `Basis κ K W`、`X'` 是 `InfinitePlace K → Matrix κ κ ℂ`——**四元数代数的基与矩阵，与 `HCParam.b` 这个格点毫无关系。** 同名不同物，我误把符号相同当成了指向相同。这条撤回。

**剩下一条待核**：`Fm.CTu`。`hTu : cT eps Fm.CYL ≤ Fm.CTu → TuSize Fm`，`TuSize` 是尺寸谓词；若它内含 `b` 的上界，`span` 就有来源。**未核。**

**另一条更弱，也列出**：`w : H → Fin m → E0 × H → ℝ` 里 `m` 是第二索引。如果 `E0 × H` 或 `w` 的支撑被 `x` 侧的尺寸控住，`m` 可能经 `w` 间接受限。**纯猜想，未核。**

`t ~ √x` 这条更麻烦：`t` 是 `Ranks` 的 rank 字段，与 `x` 的连接只能来自 `FamP`/`Fm` 侧的参数化。08 号 §7 的 P1「`ch_core` 七假设」其实就是这条的下游形态。

## 7 交付与复现

三份 Lean 文件，均 `import Mathlib`，`#print axioms` 全部 = `[propext, Classical.choice, Quot.sound]`：

| 文件 | 内容 | olean |
| --- | --- | --- |
| `ProbeMOrder.lean` | 夹逼钉住对数尺度、夹逼自由度 ≥ 456 975、小 x 反例 | 430 552 B |
| `ProbeMFromHC.lean` | `gap_accum`、`m_le_of_grid`（格点密度） | 294 232 B |
| `ProbeMBind.lean` | `bZ`、`bZ_step`、`bZ_inj`、`m_eq_card`（绑定） | 227 256 B |

注意：库里 `.lake/build/lib/lean` 只有 175 个 olean，`Formalism.LocalRingCardinality.Params.olean` **不存在**。所以 `ProbeMBind.lean` 无法 `import` 真实的 `HCParam`，只能重建最小骨架（`MiniParam`，五个字段：`b`、`e`、`gap_be`、`gap_eb`、`b_int`）。**要绑真结构，得先把 `Params.lean` 编出 olean。**

```powershell
$root = "F:\F\BSD_GRH_RH\RH_14\lean"
Set-Location $root
$paths = @("$root\src", "$root\.lake\build\lib\lean")
foreach ($p in @("aesop","batteries","Cli","importGraph","LeanSearchClient","mathlib","plausible","proofwidgets","Qq")) {
  $paths += "$root\.lake\packages\$p\.lake\build\lib\lean"
}
$env:LEAN_PATH = ($paths -join ";")
& "C:\Users\shtcl\.elan\toolchains\leanprover--lean4---v4.33.1\bin\lean.exe" -o "$root\src\ProbeMBind.olean" "$root\src\ProbeMBind.lean"
& "C:\Users\shtcl\.elan\toolchains\leanprover--lean4---v4.33.1\bin\lean.exe" "$root\src\CheckMBind.lean"
```
