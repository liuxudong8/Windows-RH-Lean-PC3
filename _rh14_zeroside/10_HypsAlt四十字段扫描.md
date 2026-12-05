# `HypsAlt` 46 字段扫描：哪些是真条件，哪些是套壳

用 09 号那条判据（能否通过 `≃ 某个 Finset` 落地）扫 `HypsAlt`。结论先给：**怀疑方向错了。`1/2` 的窟窿不在这 40 多个字段里，而在 `Ranks` 那三个裸整数上。**

## 0 结论

1. `HypsAlt`（`ThirdPlaceSeries/Hyps.lean:22-90`）共 **46 个字段**，逐条判定为四档：数据 5、真绑定 3、定量界 7、纯定性 31。
2. **只有 3 条是真"结构绑定"**：`jOn`（`= ⊤`，即满）、`irrC`（`Injective`）、`zL`（`Surjective`）。其余 31 条是纯 Prop 谓词，不含任何数字约束。
3. **唯一一条真定量界**是 `h30 : CountAllPointsClass`，它落到 `|Dcount − Dstar| ≤ exp(−c·n·f·log n)·Dstar`——指数级相对误差，很硬，但它管的是**幂等元计数偏差**，不是零点。
4. 真正的窟窿在 `Formalism.LocalRingCardinality.Params.lean:6-22` 的 `Ranks`：`m`、`k`、`t` 三个裸整数，**约束全是不等式，零条基数绑定**。而这正是 `SizeWindows` 里 `m`、`k` 的上游。

一句话：**这个库完全会用 `≃` 做基数绑定（`D7` 里就有 `eTau : Tau ≃ R.Psi`），只是没用在 `m` 上。这不是能力问题，是没做。**

## 1 判据与分档

原判据针对"数"，`HypsAlt` 的字段多数是"命题"，所以先改造成三问：

1. 该字段是否是一条**数据/选择**（不是命题）→ 档 **D**；
2. 若为命题，是否含 `≃` / `Surjective` / `Injective` / `= ⊤` / `ncard` → 档 **B**（真绑定）；
3. 否则是否含显式常数或界（`∃ C`、`≤`、`Bound`、`Decay`、`0 <`）→ 档 **Q**（定量界）；
4. 否则 → 档 **P**（纯定性谓词，无数字约束）。

## 2 四十六字段逐条

| # | 字段 | 档 | 依据 |
| --- | --- | --- | --- |
| 1 | `𝒜 : FamClass` | D | 家族类本体 |
| 2 | `σ : RawSel BundleCondition 𝒜` | D | 选择函数 |
| 3 | `cT : ℝ → ℝ → ℝ` | D | 常数函数，无约束 |
| 4 | `hEx : MinkDiv → ExS 𝒜 cT` | P | 存在性陈述 |
| 5 | `hduty : … Duty Fm` | P | 定性谓词 |
| 6 | `hRB : … IndefiniteRealisationBoundedRows` | P | 名含 Bounded，类型是结构谓词，无显式常数 |
| 7 | `hTw : … TieTwRec` | P | 定性 |
| 8 | `hPA : PrimRows3 ∧ TypesSep3` | P | 定性合取 |
| 9 | `hLamP : RowsHoldLam3` | P | 定性 |
| 10 | `hDivG : DivRows3G` | P | 定性 |
| 11 | `hDcPtG : DcPtG` | P | 定性 |
| 12 | `hTu : … TuSize Fm` | Q | 尺寸谓词，弱界 |
| 13 | `hn4 : ClassNumberFormula₂` | P | 等式型结构陈述 |
| 14 | `hLit : LitThin` | P | 定性 |
| 15 | `hWu : WuDecayOfGap` | Q | Decay，弱 |
| 16 | `hRF : RowsFinDim` | P | 有限维性 |
| 17 | `hTF : TFrame … (1/4) 3 (1/2) …` | P | 硬编码常数 `1/4`、`1/2`，见 §5 |
| 18 | `c30 : List ℝ → CountingConstants` | D | 常数包（`Cres,n0,A,Cb,C,c,cb`） |
| 19 | `hc30 : … 0 ≤ C ∧ 2*(CYL+1) ≤ A` | Q | 只下界 `A`，方向是放松 |
| 20 | `sTy : TypeP` | P | 定性 |
| 21 | `sNG : RowNGP` | P | 定性 |
| 22 | `sM : RowMainEqP` | P | 定性 |
| 23 | `sLp : LoopRowS 3 …` | P | 定性 |
| 24 | `sO : TheoremSSelected Fm 3 …` | P | 定性 |
| 25 | `h30 : CountAllPointsClass …` | Q | 唯一指数级定量界 |
| 26 | `hInstR : VolSigIndep ∧ ClassItemsAt …rank` | P | 以 `rank` 索引的结构陈述 |
| 27 | `selJ : IndefiniteRealisationJoin` | P | 定性 |
| 28 | `jOn : … .map … = ⊤` | **B** | 满射（像等于全集） |
| 29 | `hMt : … carrier 稳定` | P | 定性 |
| 30 | `rRows : SelectionDefiniteRows DR 𝒜 σ` | P | 定性 |
| 31 | `aPt0 : Conclusion6 … u` | P | 定性 |
| 32 | `aPtTw : TwistedPointIntegral` | P | 定性 |
| 33 | `aPer0 : PeriodClassSumWeyl` | P | 定性 |
| 34 | `aPerTw : TwistedPeriodAdmissible` | P | 定性 |
| 35 | `aP10 : Conclusion5Sharp ∧ TwistedColumnBoundAtT` | Q | 逐列界，弱 |
| 36 | `aAtG : … BoundByConstant … C1 ∧ familySizeBoundAtTypePrime C1` | Q | 显式 `∃ C1`，两条共用同一个 C1 |
| 37 | `aC2 : FamilySecondComplementInputs` | P | 定性 |
| 38 | `hServ : SelectionServed …` | P | 定性 |
| 39 | `cIc : ℝ` | D | 裸常数 |
| 40 | `hcI : 0 < cIc` | Q | 只正性 |
| 41 | `irrC : … LabelCountGoodInjective ∧ AllJoinA ∧ CountAllRows` | **B** | `Injective` 落在 `LabelCountGoodInjective` |
| 42 | `zL : … Function.Surjective (lPrj …)` | **B** | 满射，且以 `Fin R.m` 为索引域 |
| 43 | `tie : RealPlaceSecondLayerConditions` | P | 定性 |
| 44 | `hU : ∀ D, MassRatioUnderVolume D` | P | 定性 |
| 45 | `hG : ∀ D, GenusMassAt D 2` | P | 定性 |
| 46 | `nRest : N (D3 3 𝒜)` | P | 定性 |

统计：D = 5，B = 3，Q = 7，P = 31。

## 3 三条真绑定，以及它们绑的是什么

三条都不绑 `1/2`：

- `jOn`（`:61`）：`(V0 mu0).map (iota mu0) = ⊤`——线性映射满射到全集。绑的是局部空间，不是数。
- `irrC`（`:79`）：存在 `A : AllRows`，满足 `LabelCountGoodInjective`。绑的是**标签计数**的注入性，即 `|标签集| ≤ |行集|` 方向。
- `zL`（`:82-86`）：对每个 `hc`、每个 `k : Fin R.m`，投影 `lPrj …` 满射。**注意这里已经把 `R.m` 当索引域用**——说明 `m` 在库里是"已有对象"，但"有对象"不等于"有基数证明"。

**区别就在这里**：`Fin R.m` 能被索引，只证明 `R.m` 非空（`Fin m` 要 `m > 0` 才有元素）。它不证明 `R.m` 等于任何集合的基数。

## 4 唯一的真定量界：`h30`

`CountAllPointsClass`（`BridgeCountE.lean:72`）展开为 `CountIdempotentsClass`（`:45-59`），结论是

\[
\left|D_{\text{count}} - D^\star\right| \;\le\; \exp\!\big(-c\,n\,f\,\log n\big)\cdot D^\star
\]

指数级相对误差。这条很硬，但它的作用是"幂等元计数逼近极限"，与 `Gm`、`Gz`、零点无关。**所以它再硬也顶不到 `1/2`。**

顺带一个方向性观察：`hc30` 只要求 `A ≥ 2*(CYL+1)`，而 `A` 在 `HidaSetting` 里是门槛参数。门槛往下卡时 `A` 越大越松——**这条约束是放松型的，不是收紧型的。**

## 5 `hTF` 里第五处 `1/2`

```lean
hTF : Closed (D3 3 𝒜) fun Fm _ =>
  TFrame Fm (Fm.CYL + 1) (1 / 4) 3 (1 / 2) Fm.CTu 3
```

`(1/4)`、`(1/2)`、`3` 都是字面常数。加上已知四处（`ZeroFreeOn` 定义体、`SizeWindows` 的 `hm1/hm2`、`Gz` 目标 `x^(1/2+ε)`、`one_char` 的 `4X`），全库至少**五处**把 `1/2`（或其平方 `1/4`）当字面量写进去。

这一处需要单独核 `TFrame` 的签名才能定性——`1/4` 可能是 Maass 的谱下限、也可能只是一个 frame 参数。列为待办。

## 6 真正的窟窿：`Ranks`

`Formalism/LocalRingCardinality/Params.lean:6-22`：

```lean
structure Ranks extends Formalism.HC.Frame where
  k : ℕ
  m : ℕ
  t : ℕ
  k_even : Even k
  m_even : Even m
  t_odd : Odd t
  two_le_m : 2 ≤ m
  m_add_three_le_k : m + 3 ≤ k
  rank_add_five_le : k + m - 1 + 5 ≤ t
  three_m_lt_t : 3 * m < t
  m_le_f : m ≤ 2 * ord
  f_le_k : 2 * ord ≤ k
  m_sq_le_N : m ^ 2 ≤ k + m * (t + 1)
```

**`m`、`k`、`t` 是三个裸自然数，九条约束全是不等式，零条基数绑定。**

对比同库的 `D7`（`RhoDetPrimeEqMuTildeMulChiPow.lean:89`）：

```lean
eTau : what₂.Tau ≃ (R.Psi)
```

**这里就有 `≃`。** 说明作者知道怎么做基数绑定，`Tau` 绑到了 `Psi`，`f` 通过 `eP : Fin f ≃ PhiSet` 也绑住了——**唯独 `m` 没绑。**

而 `Ranks` 里 `m` 的下游全是裸的：

```lean
def r : ℕ := R.k + R.m - 1
def rS : ℕ := R.m / 2 - 1
def rankX' : ℕ := R.r + R.m * R.t
```

`r`、`rS`、`rankX'` 都是 `m` 的线性函数，没有一处反推 `m` 的来源。

## 7 `SizeWindows` 六参数的来源

`SizeWindows C ε x n nT nT2 m b k aE`（`GrowthBoundGivesRiemannHypothesis.lean:109-117`），`ch_core` 传入实例（`ChCore.lean:367-370`）是 `Fintype.card H`、`TT.card`、`T2.card`、`m`、`b`、`k`、`aE`：

| 参数 | 来源 | 结构绑定 | 判定 |
| --- | --- | --- | --- |
| `n` | `Fintype.card H` | 有（`Fintype`） | 结构量 |
| `nT` | `TT.card` | 有（`Finset.card`） | 结构量 |
| `nT2` | `T2.card` | 有（`Finset.card`） | 结构量 |
| `m` | `ChCore` 的裸参数 | **无** | **自由量** |
| `b` | `ChCore` 的裸参数 | 无（`SizesA` 只给正性） | 自由量（弱） |
| `k` | `ChCore` 的裸参数 | **无**（只有夹逼 `x*m ≤ k ≤ n²·x^(1/2-ε)`） | **自由量** |
| `aE` | `ChCore` 的裸参数 | 无（`SizesA`/`CharsA` 只给上下界） | 自由量（弱） |

**六个参数里三个是真结构量（`n`、`nT`、`nT2`），三个是裸的（`m`、`k`、`aE`），而 `1/2` 恰好全压在裸的那三个上。**

这就是精确的病灶定位：**不是"40 个字段藏强度"，而是"三个该绑没绑的整数"。** 把 `m`、`k` 绑到具体有限集，`1/2` 的来路就必须交代；不绑，它就只能是被挑的。

## 8 下一步

按性价比排序：

1. **`Ranks.m` 能不能绑**：找 `HCParam`（`Params.lean:50-59`，里面 `b e : Fin R.m → ℚ` 已成对出现）。`m` 很可能是 HC 参数的**长度**，则最自然的绑定是 `m = |某种权/根集|`。查 `HCParam` 的全部字段，看有没有已经隐含的 `Fintype.card`，这一步最便宜。
2. **`hTF` 的 `(1/4)`、`(1/2)`**：核 `TFrame` 签名，判断是谱参数还是纯记号。若真是谱参数，那是第五处 `1/2` 硬编码，写进 08 号 §5.1 的清单。
3. **`k` 的夹逼**：`x*m ≤ k ≤ n²·x^(1/2-ε)`。注意右端也带 `1/2`——`k` 与 `m` 是**同一对夹逼的两端**，一起绑才有意义。

## 9 复现

```powershell
& "C:\Program Files\Python310\python.exe" "C:\proj2\_rh14_zeroside\_scan_hypsalt.py"
```

脚本按两空格缩进切分 `Hyps.lean:23-90`，输出 46 条字段名、类型文本、绑定关键词、定量关键词。绑定关键词集：`≃ / Equiv / Surjective / Bijective / Injective / ⊤ / ncard / Fintype.card`。
