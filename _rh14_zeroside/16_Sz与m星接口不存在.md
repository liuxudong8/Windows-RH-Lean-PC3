# 16 · `Sz` 与 `m★`：接口不存在

## 0 结论

**`Sz` 与 `m★` 之间没有接口可接。** 不是「接口还没找到」，是**主链里 `m` 根本不是算术对象**——它是 `Fin m` 的索引基数与不等式里的乘子，从未与 `Λ`、`π`、`x` 的算术量发生关系。

`m★ := π(⌊√x⌋)` 落窗这一结果是真数学（15 号，无条件、公理干净），但**它填的不是 `m` 该填的东西**。`m★ ≈ √x/log√x` 与 `m` 的窗口 `≈ √x` 量级吻合，纯属数值巧合，语义无关。

## 1 `Sz` 的定义里没有 `m`

```lean
-- Formalism/StatementOC.lean:11
def Sz (x : ℝ) : ℝ := ∑ n ∈ Finset.Icc 1 ⌊x⌋₊, Λ n * (x / n - 1)

-- :13
def Gz (x : ℝ) : ℝ := Sz x - x * Real.log x + (1 + Real.eulerMascheroniConstant) * x
```

求和指标跑遍 `⌊x⌋₊`，项是 `Λ n * (x/n − 1)`。**没有 `m`，没有 `√x` 的截断，没有任何计数。** `Gz` 是 `Sz` 的线性变换，同样不含 `m`。

`m` 第一次出现是在 `SizeWindows`，而 `SizeWindows` 的**定义体里 `Sz` 和 `Gz` 都不出现**：

```lean
-- Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean:109-117
def SizeWindows (C ε x : ℝ) (n nT nT2 m : ℕ) (b k aE Err : ℝ) : Prop :=
  3 ≤ x ∧ 0 < ε ∧ 0 ≤ C ∧ 0 < n ∧ 0 < b ∧ 0 ≤ aE ∧ aE ≤ 2 * x * b ∧
  x ^ (-(ε / 8)) * n / 2 ≤ nT ∧
  x ^ (-ε) ≤ (nT2 : ℝ) / n ∧ nT2 ≤ n ∧
  x ^ ((1 : ℝ) / 2 - ε) ≤ m ∧ (m : ℝ) ≤ x ^ ((1 : ℝ) / 2 + ε / 2) ∧      -- :113
  x * m ≤ k ∧ k ≤ (n : ℝ) ^ 2 * x ^ ((1 : ℝ) / 2 - ε) ∧                     -- :114
  Err ≤ x ^ (C * ε) * ((nT : ℝ) * aE * (1 + (m : ℝ) ^ 2 / k)                -- :116
    + m * ((2 * n) * m * b * x ^ ε + nT2 * k * b * x ^ ε / (n * (n * x ^ (-ε))))) ∧
  26 ≤ x ^ (3 * ε / 8)
```

**`SizeWindows` 是一个纯参数可行域**：九个变量的相互不等式，没有一个变量承载 `Λ` 或 `ψ` 的内容。

## 2 `m` 在链里的三个角色

**角色一：乘子。** `Gz x` 的系数里带 `m`：

```lean
-- :104  GrowthInequalityForm
(TT.card : ℝ) * m * b * (delta2 T2 / 2) * (Gz x - 4 * x ^ ((1 : ℝ) / 2 + ε))
  ≤ Err + 2 * (TT.card : ℝ) * m * b / x

-- :121  GrowthSizeBound
(nT : ℝ) * m * b * (((nT2 : ℝ) / n) / 2) * (Gx - 4 * x ^ ((1 : ℝ) / 2 + ε))
  ≤ Err + 2 * (nT : ℝ) * m * b / x
```

`m` 越大，左边系数越大，同一条 `Err` 能容忍的 `Gz` 越粗。**它是信噪比的放大器，不是被控量。**

**角色二：`topExcess` 的求和长度。** 见 `:84`，`m` 经 `topExcess D N ell TT a w ≤ Err` 进 `Err`。

**角色三：`Fin m` 的索引基数。** `w : H → Fin m → E0 × H → ℝ`，见 `:78`、`:101`、`:126`。

**三个角色都不含算术内容。** `Fin m` 上求和，`m` 多大就多少项，但每一项的值由 `w` 给，`w` 的约束在 `NodeSizes`：

```lean
-- :71-74
def NodeSizes {m : ℕ} (T2 : Finset H) (b b' η : ℝ) (w : H → Fin m → E0 × H → ℝ) : Prop :=
  (∀ u0 j ρ, InPhi ρ → 0 < w u0 j ρ) ∧
  (∀ u0 j ρ, IsThickAt T2 u0 ρ → b ≤ w u0 j ρ ∧ w u0 j ρ ≤ b + η + 1) ∧
  (∀ u0 j ρ, InPhi ρ → ¬ IsThickAt T2 u0 ρ → w u0 j ρ ≤ 2 * b')
```

**注意 `NodeSizes` 的签名里 `m` 只是 `Fin m` 的类型参数，定义体里一次都没用到 `m`。** 也就是说 `w` 的每个分量都受同样的界约束，`m` 增减只改变项数，不改变任何界。

## 3 `GrowthInequalityHypotheses` 全文：九条，零条连 `m` 与 `x`

```lean
-- :78-85
def GrowthInequalityHypotheses (D : ArithData H) (ell : …) (N : ℕ) {m : ℕ} (TT T2 : Finset H) (a : H → ℝ)
    (w : H → Fin m → E0 × H → ℝ) (x ε b b' η X' θ Cd CL Err : ℝ) : Prop :=
  3 ≤ x ∧ 0 < b ∧ 0 ≤ η ∧ 0 < X' ∧ 0 < b' ∧ b' * X' ≤ x * b ∧ 0 ≤ θ ∧ 0 ≤ Cd ∧        -- ① 数值门槛
  (∀ t ∈ TT, |a t / b - x| ≤ 1) ∧                                                      -- ② a 贴近 x
  NodeSizes T2 b b' η w ∧                                                              -- ③ w 的界
  (∀ u0 j t ρ, t ∈ TT → InPhi ρ → a t / w u0 j ρ ≤ N) ∧                                -- ④ w 与 N
  topExcess D N ell TT a w ≤ Err ∧                                                     -- ⑤ 超量进 Err
  ThinScales D ell X' θ ∧ LipW D ell ∧ DerivInt D ell Cd ∧ ValuesAtX D ell x ε CL        -- ⑥ 六条解析假设
```

**逐条看 `m` 的地位：**

- ① 八条纯数值不等式，`m` 不在其中；
- ② 对 `a` 的约束，与 `m` 无关；
- ③ `NodeSizes`，`m` 只是类型参数，定义体不用；
- ④ 量词里的 `j : Fin m` 是哑变量，`m` 不在结论里；
- ⑤ `topExcess` 内部对 `j : Fin m` 求和，`m` 进 `Err` 的量而非 `Err` 的界；
- ⑥ 六条全在 `(D, ell, X', θ, x, ε, CL)` 上，`m` 一次不出现。

**结论：`m` 在这套假设里没有任何下界来源，除了 ② 与 ④ 间接经 `a/b ≈ x` 与 `w ≥ b` 挤出的 `m ≥ ?`——而那是 `TT` 的元素个数方向，不是 `x` 的方向。**

与 11 号的旧结论完全吻合：`Ranks`（`Params.lean:6-22`）对 `m` 只给 `2 ≤ m < t/3`，而 `t` 与 `x` 无连接；`HCParam`（`:50-69`，13 字段）零个 `Fintype.card`。

## 4 数学上确实有联系，但链里没有用它

`Λ n ≠ 0` 当且仅当 `n` 是素数幂。所以

$$
m^\star = \pi(\lfloor\sqrt{x}\rfloor) = \#\{\, n \le \sqrt{x} : \Lambda(n) \ne 0,\ n \text{ 素数}\,\}
$$

**它确实是 `Sz` 求和指标下段 `n ≤ √x` 中活跃项的个数。** 这层联系是实的。

但它要变成可用，需要把计数换成和：

$$
\sum_{n \le \sqrt{x}} \Lambda(n)\cdot\frac{x}{n} \;\approx\; m^\star \cdot \overline{\Lambda/n}
$$

这条要用分部求和（`∑ Λ(n)/n ≈ log y`，`∑_{n≤y} Λ(n) ≈ y`），得

$$
\sum_{n \le \sqrt{x}} \Lambda(n)\left(\frac{x}{n}-1\right) \approx \frac{x}{2}\log x
$$

——**正好是 `Sz` 主项 `x log x` 的一半**，而 `m★` 只在这个 `≈` 的**计数因子**里露过一次面。要把 `m★` 用到 `Gz` 界上，必须整段做分部求和估计，且最后 `m★` 会被 `√x` 本身换掉（因为 `π(y) ≈ y/log y`，主项由 `y` 定不由 `π(y)` 定）。

**换句话说：`m★` 在 `Sz` 的估计里是可消去的中间量。** 计数只是 `√x/log√x`，任何 `π` 的下界都能替代它。

## 5 `m★` 填进去数值上合法，甚至更优

这一点要说清楚，否则会被误读成「`m★` 填不进去」。

**合法：**

- `:114` 的 `x*m ≤ k`：取 `m = m★ ≈ √x/log√x`，得 `k ≥ x^{3/2}/log√x`。另一端 `k ≤ n² x^{1/2-ε}` 给 `n² ≥ x/(log√x) · x^ε`。`n = |H|` 自由，`H` 是 `∃` 的任意有限交换群，阶无上界——**吃得下**。
- `:113` 的两端：15 号的 `mStar_window_uncond` 直接给。

**更优：**

`:116` 的 `Err` 界里两项都随 `m` 单调增：

$$
\mathrm{Err} \le x^{C\varepsilon}\left(n_T a_E\left(1+\frac{m^2}{k}\right) + m\left(2n\,m\,b\,x^{\varepsilon} + \frac{n_{T2}\,k\,b\,x^{\varepsilon}}{n\cdot n x^{-\varepsilon}}\right)\right)
$$

`m²/k` 在 `m = √x/log√x`、`k ≈ x^{3/2}/log√x` 时是

$$
\frac{m^2}{k} = \frac{x/\log^2\sqrt{x}}{x^{3/2}/\log\sqrt{x}} = \frac{1}{\sqrt{x}\log\sqrt{x}}
$$

**比 `m = √x` 时的 `1/√x` 还小一个 `log` 因子。** 所以 `m★` 让 `Err` 的允许值更紧，对后面 `GrowthSizeBound` 的 `Gz ≤ x^{1/2+(C+3)ε}` 是**正向**的。

**所以 `m★` 不是错的填充，是一个优的填充。** 问题只在：**它优的是「参数可行域」，不是「被控量」**。`Err` 变小不等于 `Gz` 变小——`Gz` 的界来自 `GrowthInequalityForm`（`:99`）那条**假设**，而那条假设的 LHS 里 `Gz` 的系数也被 `m` 放大了同样的量。**系数变大与 `Err` 变小同阶，净效果为零。**

**这就是净收益为零的技术原因：`m` 在不等式两边以同样的幂次出现。** 把 `m` 从 `√x/log√x` 换到 `√x`，两边同乘 `log√x`，不等式等价。

## 6 定性：13–15 号填的不是 `m` 该填的东西

到这里必须下判词。

`m` 的原意由 `Ranks`（`Params.lean:6-22`）给定：`m` 与 `k` 一起构成 `r := k+m-1`、`rS := m/2-1`、`rankX' := r+m*t`——**是组合维数**，来自 `Fin m` 的索引结构，不是任何算术计数。

`π(√x)` 与它量级吻合（都 `≈ √x`）纯属巧合：一个是「`Fin` 的长度」，一个是「不超过 `√x` 的素数个数」。**把后者塞进前者，形式上总能过（因为只要求夹在窗口里），语义上没有接通任何东西。**

13 号到 15 号这条链的产出，客观地说是：

| 项 | 状态 |
|---|---|
| `m★ := π(⌊√x⌋)` 定义 | 干净，无 `ε`、无 `≈` |
| `m★` 落在 `[x^{1/2-ε}, x^{1/2+ε/2}]` | **无条件证明成立**（用 Chebyshev 二进下界 + 131 072 整数穷举） |
| `m★` 与 `m` 的语义对应 | **不存在** |
| `m★` 对 `Gz` 界的净贡献 | **零**（两边同幂次，可约去） |

**所以：`SizeWindows` 的 16 个合取项里，第 113 行那两条确实可以换成定理——但换掉之后剩下的 14 条一条没动，`Gz` 的界一条没动。**

## 7 下一步只有两个方向

**方向甲：纯形式收益，把 `SizeWindows` 的自由量减一。**

做 `SizeWindowsFeasible`：取 `m := m★`，配 `n, k, b, Err` 的具体值使 16 条同时成立。这是 15 号之后的自然延伸，好处是把「`m` 自由」这条从审计清单上划掉，坏处是对 `Gz` 零贡献。**投入产出：一次 Lean 文件加若干 rpow 算术。**

**方向乙：回到真正的靶点。**

`Gz x = x − ψ(x)`，`Gz ≤ x^{1/2+(C+3)ε}` 就是 RH。而这条界的来源是 `GrowthInequalityForm`（`:99-105`）——**一个 `Prop`，不是定理**。整条链的真实承重点在这里，不在 `m`。

要查的是：`GrowthInequalityForm` 在库里是否被证明；若被证明，它依赖哪些假设；若没被证明，`RiemannHypothesisOfBalanceAndGrowthData`（`:131-134`）是不是把「`∀ C ε, ∃ x₀, ∀ x ≥ x₀, GrowthInequalityDataExists`」当成了**唯一的外部输入**——如果是，那 RH 就是「由某个未被证明的存在性命题蕴含」，不是「已证」。

**我的判断：走乙。** 甲做完只是把审计表上的一行划掉，对「RH 是否真被证明」这个真问题零推进。
