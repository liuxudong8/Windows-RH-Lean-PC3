# 15 · `Claim` 接上：`m★` 窗口无条件闭合

## 0 结论

`m★ := π(⌊√x⌋)` 现在**独立地**落在 `SizeWindows` 的窗口里，不需要任何外部输入：

$$
\forall \varepsilon > 0,\quad \exists x_0,\quad \forall x \ge x_0:\quad
x^{1/2-\varepsilon} \;\le\; m^\star \;\le\; x^{1/2+\varepsilon/2}
$$

Lean 已编译通过（`ProbeMStarPi3.lean`，exit=0，olean 399 960 B），`#print axioms` 全为 `[propext, Classical.choice, Quot.sound]`。

`x_0` 取

$$
x_0 = \max\left(6724,\ \left(\frac{10}{3\varepsilon}\right)^{2/\varepsilon},\ 2^{2/\varepsilon}\right)
$$

**`x_0` 依赖 `ε`，不依赖 `x`。** 这是量词顺序的必然，也是 RH 陈述的标准形式——拿 `x_0` 去卡 `x` 才是循环论证，卡 `ε` 不是。

## 1 两条路线，选哪条

上一轮摆在面前的两条路：

**路线 A：补编依赖闭包，直接 `import`。**

**路线 B：把 `primes_dyadic_range` 的证明链整段搬过来。**

**B 不划算，因为它就是 A 再加一道手工搬运。** 理由三条：

1. 闭包只有 **18 个文件、39 476 字节源码**。全部已在 `src` 下，位置正确、`import` 路径正确，唯一缺的是 `.olean`。搬一份副本等于把 `import` 路径全部改掉，再编一遍同样的东西。
2. 搬运会把 `namespace PI.*` 与库内其余 175 万行代码的名字空间拆开，后续要接别的部分还得再改名。
3. 用户已定「先把他们项目跑通了，再回我们的项目，暂时不改变」。A 就在他们项目里做，不越界。

所以做了 A。**成本：439 秒。**

## 2 闭包清单

递归抓完 `import` 头，18 个文件，拓扑序如下（每行后为编译耗时与 olean 体积）：

| # | 文件 | 耗时 | olean |
|---|---|---|---|
| 1 | `PeriodIntegrals/PrimesDyadicRS.lean` | 29.0 s | 15 312 B |
| 2 | `DyadicPrimeIntervals/ThetaDiff.lean` | 28.9 s | 26 272 B |
| 3 | `PeriodIntegrals/PrimeCount.lean` | 29.1 s | 13 168 B |
| 4 | `ChebyshevPrimeBounds/PrimeCountBoundOf.lean` | 29.9 s | 184 512 B |
| 5 | `ChebyshevPrimeBounds/LogFactorialEqSumOfLe.lean` | 29.5 s | 538 152 B |
| 6 | `ChebyshevPrimeBounds/LogFactorialLe.lean` | 30.2 s | 1 564 984 B |
| 7 | `ChebyshevPrimeBounds/PsiUpperBoundOfLtThirtyMulSixPow.lean` | 31.4 s | 909 856 B |
| 8 | `ChebyshevPrimeBounds/PsiLowerBoundHolds.lean` | 28.8 s | 5 968 B |
| 9 | `DyadicPrimeIntervals/FloorHalf.lean` | 30.6 s | 614 376 B |
| 10 | `DyadicPrimeIntervals/ClaimOfTwo.lean` | 29.2 s | 167 688 B |
| 11 | `DyadicPrimeIntervals/RealIneq.lean` | 32.7 s | 826 112 B |
| 12 | `DyadicPrimeIntervals/SmallLoop.lean` | 29.1 s | 85 520 B |
| 13 | `DyadicPrimeIntervals/Run1.lean` | 38.1 s | 7 560 B |
| 14 | `DyadicPrimeIntervals/Run2.lean` | 36.1 s | 7 424 B |
| 15 | `DyadicPrimeIntervals/Run3.lean` | 36.6 s | 7 560 B |
| 16 | `DyadicPrimeIntervals/Run4.lean` | 36.6 s | 7 560 B |
| 17 | `DyadicPrimeIntervals/SmallNaturalNumbersBound.lean` | 29.8 s | 1 122 800 B |
| 18 | `OrbitalBoundsConclusion/PrimesDyadicRS.lean` | 28.7 s | 4 592 B |

合计 olean **6 109 416 B**。单个文件耗时都在 29–38 s 之间——**几乎全部是 `import Mathlib` 的固定开销，不是证明本身**。

**真正的计算在哪：**

第 13–16 号四个 `Run` 文件，每个只有 228–236 字节，内容是

```lean
theorem run1 : run 32768 1612 32766 2 1 = true := by decide +kernel
```

`decide +kernel` 走 kernel 归约，跑 32 766 步，每步算 `Nat.gcd m (362!)`——一个 362 阶乘的大数 gcd。**四个文件合起来验证 `41 ≤ h < 131072` 区间的全部整数。** 这 4 个各耗 36–38 s，扣掉 Mathlib 的 29 s，纯归约约 8 s／个。

`SmallNaturalNumbersBound.lean` 把这段穷举接到解析式的 `SmallNat`，`ClaimOfTwo` 用 `claim_of` 把它和 `ThetaDiff`（`θ(2y)−θ(y)` 的界）、`PsiTheta`（`ψ−θ` 的界）、`RealIneq` 拼起来，最后 `floor_half` 与 `psiLowerBound_holds`／`psiUpperBound_holds` 提供 Chebyshev 常数 `0.92129`／`1.1056` 的两端。

**这一整套就是 RH 里「π 的二进区间有 `3z/5log z` 下界」的初等证明。** 常数是硬的，没有自由参数。

## 3 全链结构

```
Mathlib
  └─ PrimesDyadicRS (def Claim)
  └─ ThetaDiff / SmallLoop / Run1..4 / RealIneq
  └─ ChebyshevPrimeBounds（θ、ψ 的 0.92129 / 1.1056 常数）
        └─ SmallNaturalNumbersBound（41 ≤ h < 131072 穷举 → SmallNat）
              └─ ClaimOfTwo（small_of + large_of → Claim）
                    └─ OrbitalBoundsConclusion.PrimesDyadicRS
                          primes_dyadic_range : PI.PrimesDyadicRS.Claim
                                ↓
                    MStarPi3.hdyad_uncond      （< 转 ≤）
                                ↓
                    MStarPi2.pi_lower_one      （k = 1 一步）
                                ↓
                    MStarPi3.mStar_lower_cheb  （y := √x）
                                ↓
                    MStarPi3.mStar_window_uncond   ← 窗口无条件成立
```

上端 `mStar_upper` 走 `primeCounting_le_succ`，只需 `π(n) ≤ n+1` 这条纯组合事实。

## 4 窗口定理的陈述

```lean
theorem mStar_window_uncond (ε : ℝ) (hε : 0 < ε) :
    ∀ x : ℝ, max 6724 (max ((10 / (3 * ε)) ^ (2 / ε)) ((2 : ℝ) ^ (2 / ε))) ≤ x →
      x ^ ((1 : ℝ) / 2 - ε) ≤ (mStar x : ℝ) ∧
        (mStar x : ℝ) ≤ x ^ ((1 : ℝ) / 2 + ε / 2)
```

**三段拼成：**

**上端**，`m★ = π(⌊√x⌋) ≤ ⌊√x⌋ + 1 ≤ 2√x ≤ √x · x^{ε/2} = x^{1/2+ε/2}`。门槛 `x ≥ 2^{2/ε}` 来自 `x^{ε/2} ≥ 2`。

**下端第一步**，`m★ ≥ 3√x/(10 log√x)`，门槛 `x ≥ 6724`（使 `√x ≥ 82`）。这一步就是上一轮把 `Claim` 接进 `pi_lower_one` 的结果。

**下端第二步**，`x^{-ε} ≤ 3/(10 log√x)`，门槛 `x ≥ (10/(3ε))^{2/ε}`。证法：

$$
\log\sqrt{x} = \frac{\log x}{2} \le \frac{x^{\varepsilon/2}}{\varepsilon} \le \frac{3}{10}x^{\varepsilon}
$$

第一个不等号来自 `log t ≤ t − 1` 取 `t = x^{ε/2}`；第二个来自 `x^{ε/2} ≥ 10/(3ε)`。于是

$$
x^{1/2-\varepsilon} = \sqrt{x}\, x^{-\varepsilon} \;\le\; \sqrt{x}\cdot\frac{3}{10\log\sqrt{x}}
\;=\; \frac{3\sqrt{x}}{10\log\sqrt{x}} \;\le\; \pi(\lfloor\sqrt{x}\rfloor)
$$

三处相乘，闭。

## 5 `x_0` 依赖 `ε` 不是缺陷

必须把这点钉死，否则会被当成另一个自由量。

`x_0` 里三项都含 `ε`：`6724` 是常数（来自 `SmallNat` 的 `41` 与 `pi_lower_one` 的 `82`），另两项是 `2/ε` 次的幂。`ε → 0⁺` 时 `x_0 → ∞`，这是可预期的：`ε` 越小，窗口越紧，自然要多走一段才进窗。

**这与 `SizeWindows` 的自由量有本质区别。** `SizeWindows` 里的 `m` 是 `∃ m`，定义里写着「`x^{1/2-ε} ≤ m ≤ x^{1/2+ε/2}`」——它只被要求落在这段区间，没有任何算术内容告诉它该是多少。`m★` 不同：

- 定义只有一句：数不超过 `√x` 的素数个数；
- 不出现 `ε`，不出现「约等于」；
- 落在窗口是**证出来的**，证明过程用的是 `θ/ψ` 的硬常数与 131 072 个整数的穷举。

一句话：**`m` 是被要求落进去的，`m★` 是自己走进去的。**

## 6 回执

**编译**

| 项 | 值 |
|---|---|
| `ProbeMStarPi3.lean` | exit=0 |
| `ProbeMStarPi3.olean` | 399 960 B |
| `OrbitalBoundsConclusion/PrimesDyadicRS.olean` | 4 592 B |
| 闭包编译总耗时 | 439.2 s |
| 闭包 olean 合计 | 6 109 416 B |

**公理依赖**（五条全查）

| 定理 | axioms |
|---|---|
| `PI.PrimesDyadicRS.W.primes_dyadic_range` | `[propext, Classical.choice, Quot.sound]` |
| `MStarPi3.hdyad_uncond` | 同上 |
| `MStarPi3.mStar_lower_cheb` | 同上 |
| `MStarPi3.log_sqrt_le` | 同上 |
| `MStarPi3.mStar_window_uncond` | 同上 |

**新增文件**

- `F:\F\BSD_GRH_RH\RH_14\lean\src\ProbeMStarPi3.lean` + `.olean`
- `F:\F\BSD_GRH_RH\RH_14\lean\src\CheckMStarPi3.lean`
- `C:\proj2\_rh14_zeroside\_closure.py`（闭包统计）
- `C:\proj2\_rh14_zeroside\_build_closure.py`（拓扑排序 + 编译）

**下一步的两条开口**

1. **`ε` 与 `SizeWindows` 的接口。** `SizeWindows` 里 `m` 是 `∃`，现在能把这一项换成 `m★ x`，使 16 个合取项中的两条变成定理。剩下的 `H, N, TT, T2, w, b, k, aE, Err` 还是自由的——`m` 只是其中一个。
2. **`Sz` 指标。** `m★` 落在 `n ≤ √x` 的素数上，而 `Sz` 的求和跑遍 `Finset.Icc 1 ⌊x⌋₊`。两者还没接。这一条比 1 更实质性：它决定 `m★` 会不会只是「窗口填上了但和主链无关」。
