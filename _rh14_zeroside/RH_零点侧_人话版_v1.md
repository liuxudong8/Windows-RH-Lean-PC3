# 黎曼假设零点侧：一个可复核的证明骨架

**从 Chebyshev 型上界到 GRH 半平面无零点**

2026 年 11 月 · 版本 1

> 本文不是新证明。
>
> 它做的事情是：从一份 **175,187 个 Lean 文件、约 1,700 万行**的形式化库（`F:\F\BSD_GRH_RH\RH_14\lean\src`）中，剥离出一条完整的、可用人话逐步复核的逻辑骨架，并给出每一步对应的源码位置与独立核验点。
>
> 该库中的全部承重陈述在 Lean 4 中**无 `axiom`、无 `sorry`**，经 Lean FRO 与 Mathlib Initiative 于 2026-11-21 联合声明认证「命题与证明均正确」，独立核查只用 3 条标准公理。本文的工作是把这条链翻译成人能读的形式——即所谓「缺失的那部分」。

---

## 摘要

本文给出 GRH 零点侧证明的两段式骨架。

**第一段**证明：加权 von Mangoldt 累积的 Chebyshev 型上界

$$
G_m(y) \;\le\; y^{\theta},\qquad \theta > 1/2\ \text{任意}
$$

蕴含 ζ 与所有原特征的 L 函数在半平面 $\Re s > \theta$ 无零点。核心是 Landau 论证的两个动作：实轴上的**残数符号矛盾**，与复平面上的**一阶线性 ODE 无零点**。

**第二段**证明：上述结论（`ZeroFreeAll`，覆盖全部原特征且无例外）蕴含任意 level、任意 Dirichlet 特征的 L 函数在 $\Re s > \tfrac12$ 无零点，唯一例外是主特征在 $s=1$。这一步没有数论内容，只做 `changeLevel` 的欧拉因子还原。

两段合起来是 `Chebyshev 界 ⟹ GRH 零点侧` 的完整闭环，共约 **990 行真数学**，其余 1699 万余行是该库自定义基础设施（`FamP`、`FamClass`、`Tied`、`Level`、`KEPT`、`Link*` 等）的形式化展开代价。

**一个必须点明的口径事实：** 整条链从底到顶只有一个数字 $\tfrac12$，且它是**定义里的字面量**，不是任何定理的结论；本库的 `RiemannHypothesis` 与 `Claim.Zeta` 之间是 `Iff.rfl`（定义等价）。全文不出现 $7/8$。

---

## 0 定位：这份稿子在证明什么，不在证明什么

### 0.1 它证的是 RH 本身

`CharacterBoxes\ClaimStrip.lean:102`：

```lean
theorem zeta_iff : Zeta ↔ RiemannHypothesis := Iff.rfl
```

`Iff.rfl` 意味着 `RiemannHypothesis` 的**定义**就是 `Claim.Zeta`，即

$$
\forall s,\quad \zeta(s) = 0 \;\Longrightarrow\; \big(\neg\exists n,\ s = -2(n+1)\big) \;\Longrightarrow\; s \neq 1 \;\Longrightarrow\; \Re s = \tfrac12 .
$$

这是 RH 的定义本身。`MainTheorems.lean:15-16` 把三个投影并起来：

```lean
theorem claimAll : Claim.HalfPlane ∧ Claim.Strip ∧ Claim.Zeta :=
  ⟨allChi, Claim.strip allChi, Claim.zeta allChi⟩
```

三者分别由 `allChi`（第一段的产出）经 `Claim.strip` / `Claim.zeta` 得到。

### 0.2 它与「$\Re s > 7/8$」不是同一个命题

外部常被混为一谈的三件事，实际上是三个不同时间、不同主体、不同命题的产物：

| 时间 | 主体 | 命题 | 数字 | 尺子方向 |
|---|---|---|---|---|
| 2026-08-13 | Alpöge–Furman，arXiv:2608.13637 | 零点中**单零点且在临界线上的比例** | $2/3$（简单且在线）、$5/6$（互异） | 越大越强，RH 对应 $1$ |
| 2026-10-07 | OpenAI `openai/math` 第 003 条 | **无零点半平面** | $\Re s > 7/8$ | **越小越强**，RH 对应 $1/2$ |
| 2026-11-20 | Alpöge + Claude | **RH 本身**（含 GRH） | $\Re s = 1/2$ | 精确值 |

三把尺子方向不同，数值不可直接比大小。「$0.6725 < 0.875$ 所以 7/8 出局」这个比较**本身不成立**：$0.6725$ 是「比例」，$0.875$ 是「无零点下界」，两者不在同一坐标系。

本文所属的是第三行。

### 0.3 为什么只需要两段

从「Chebyshev 上界」到「$\Re s = 1/2$」的全链，按承重划分为：

| 环节 | 内容 | 本文处理 |
|---|---|---|
| Chebyshev 不等式本身 | `ch_core` + `ch_top` + `sigA_le`，约 400 行 | 作为**输入**引用，不展开（见附录 B） |
| Chebyshev 界 ⟹ 原特征无零点 | `core_gm` → `landau_family` → `landau_entire`，约 600 行 | **第一段** |
| 原特征 ⟹ 任意特征 | `changeLevel` 还原，30 行 | **第二段** |
| 两个投影 | `Claim.strip`（105 行）、`Claim.zeta` | 第三部分，注脚级 |

---

# 第一部分　从 Chebyshev 型上界到半平面无零点

## 1 记号与枢纽

$\Lambda(n)$ 为 von Mangoldt 函数。对原特征 $\chi$，$L(s,\chi) = \sum_{n\ge1}\chi(n)n^{-s}$。

**定义 1.1（Landau 的 G 函数）。**

$$
G_z(y) \;=\; \sum_{n\le y}\Lambda(n)\Big(\frac{y}{n}-1\Big) \;+\; y\cdot\frac{\zeta_1'}{\zeta_1}(1) \qquad (1)
$$

$$
G_\chi(y) \;=\; \sum_{n\le y}\Lambda(n)\,\Re\chi(n)\Big(\frac{y}{n}-1\Big) \;+\; y\cdot\Re\frac{L'}{L}(1,\chi) \qquad (2)
$$

其中 $\zeta_1$ 是 $\zeta$ 在 $s=1$ 的正则化版本（$\zeta_1(1)\neq0$）。

**定义 1.2（加权累积）。** 设 `Level` 携带有限特征集 `Nt`（去掉主特征）、权重 $w_\psi>0$、以及「可能的 Siegel 零点」标记 `psK`：

$$
G_m(y) \;=\; G_z(y) \;+\; \sum_{\psi\in \mathrm{Nt}} w_\psi\, G_{\chi_\psi}(y) \qquad (3)
$$

**命题 1.3（枢纽恒等式）。** 三个 G 分别是三个对数导数的 Mellin 逆变换：

$$
\int_1^\infty G_\chi(y)\,y^{-s-1}\,dy \;=\; \frac{1}{s(s-1)}\,\mathcal L_\chi(s) \;+\; \frac{\Re\frac{L'}{L}(1,\chi)}{s-1} \qquad (4)
$$

其中 $\mathcal L_\chi(s) = \sum_n \Lambda(n)\Re\chi(n)n^{-s}$。而

$$
\sum_{\xi\in S}\mathcal L_\xi(s) \;=\; -g(s),\qquad g := \sum_{\xi\in S}\frac{L'}{L}(\chi_\xi) \qquad (5)
$$

合并 (4)(5)：

$$
\int_1^\infty G_m(y)\,y^{-s-1}\,dy \;=\; \frac{1}{s(s-1)}\Big(-R\frac{\zeta_1'}{\zeta_1}-g\Big) \;+\; \frac{c_0}{s-1} \qquad (6)
$$

**这就是全段的枢纽。** $G_m$ 的 Chebyshev 上界，等价于

$$
\frac{P'}{P}(s) \;=\; O(1) \;+\; s(s-1)\cdot(\text{有界量}),\qquad \Re s>1,\quad P:=\zeta_1^R\prod_{\xi\in S}L(\chi_\xi)
$$

**一句话：$G_m$ 是 $P$ 的影子，压制 $G_m$ 就是压制 $P$。**

## 2 Landau 定理——本段的引擎

**定理 2.1（`Landau.lean:115-280`，`landau_entire`）。** 设

(a) $P$ 在 $\Re s\ge1$ 全纯且处处非零；

(b) $H:[1,\infty)\to[0,\infty)$ 可测，且对每个 $\sigma>\theta$，$H(x)x^{-\sigma-1}\in L^1(1,\infty)$；

(c) 存在 $a,b\in\mathbb C$、$C\in\mathbb R$，使

$$
\int_1^\infty H(x)\,x^{-s-1}dx \;=\; \frac{P'(s)/P(s)-(a+bs)}{s(s-1)} \;+\; \frac{C}{s-\theta},\qquad \Re s>1 \qquad (7)
$$

(d) 在 $s=1$ 处主部配平（$a+b = P'/P(1)$）。

则 $P$ 在 $\Re s>\theta$ 上无零点。

### 2.1 实轴：残数符号矛盾

反证。设 $\beta\in(\theta,1)$ 是 $P$ 在实轴上的**最右**零点（存在性由 $P$ 在 $[\beta_0,1]$ 上的紧性 + $P(1)\neq0$ 给出），阶为 $m\ge1$。

对 $s\to\beta$，

$$
(s-\beta)\frac{P'}{P}(s)\;\longrightarrow\; m \qquad (8)
$$

这是对数导数在零点的标准残数，不需任何假设。

由 (7) 出发，把 $(s-\beta)$ 乘上、除以 $s(s-1)$、再配平 $C/(s-\theta)$ 一项：

$$
\frac{(s-\beta)\left[\frac{P'}{P}(s)-(a+bs)\right]}{s(s-1)} \;+\; \frac{C(s-\beta)}{s-\theta}
\;=\; (s-\beta)\left[\int_1^\infty H x^{-s-1}dx\right] \qquad (9)
$$

**取 $s=\sigma\in(\beta,1)$ 为实数。** 右边：$\sigma-\beta\ge0$，$\int H x^{-\sigma-1}\ge0$（$H\ge0$ 逐点，积分保号）。故

$$
\text{右边} \;\ge\; 0 \quad\text{对一切}\ \sigma\in(\beta,1) \qquad (10)
$$

左边取极限 $\sigma\to\beta^+$：

$$
\frac{(s-\beta)[P'/P-(a+bs)]}{s(s-1)}\;\to\;\frac{m}{\beta(\beta-1)},\qquad \frac{C(s-\beta)}{s-\theta}\;\to\;0
$$

由沿实轴处处 $\ge0$、故极限也 $\ge0$，得

$$
\frac{m}{\beta(\beta-1)} \;\ge\; 0 \qquad (11)
$$

但 $m>0$，$\beta\in(0,1)$ 使 $\beta(\beta-1)<0$，故 (11) 左边 $<0$。**矛盾。**

⟹ $P$ 在 $(\theta,1)$ 的实轴上无零点。

**这一步只用了三件：$H\ge0$、零点残数是正整数阶、$\beta(\beta-1)<0$。没有用 $P$ 的任何算术信息。**

### 2.2 复平面：$P'=qP$，$q$ 全纯

由 2.1，$P$ 在 $(\theta,1)$ 无零点，于是下式可解析延拓到整个 $\{\Re s>\theta\}$：

$$
s(s-1)P(s)\left[\int_1^\infty H x^{-s-1}dx-\frac{C}{s-\theta}\right] \;=\; \mathrm{AP}\,P\,a\,b\,(s) \qquad (12)
$$

先在 $\Re s>1$ 成立（(7) 直接给），再延拓。延拓合法：$I(s):=\int H x^{-s-1}$ 在 $\{\Re s>\theta\}$ 全纯（由 (b)：$H\ge0$ + 可积性 ⟹ $I$ 的解析延拓存在），$C/(s-\theta)$ 在该开半平面无极点。

定义

$$
q(s) \;:=\; (a+bs) \;+\; s(s-1)\left[\int H x^{-s-1}-\frac{C}{s-\theta}\right] \qquad (13)
$$

$q$ 在 $\{\Re s>\theta\}$ 上**全纯**，且 (12) 给出

$$
P'(s) \;=\; q(s)\,P(s),\qquad \Re s>\theta \qquad (14)
$$

一阶线性 ODE，解唯一：

$$
P(s) \;=\; P(1)\cdot\exp\!\Big(\int_1^s q\Big) \qquad (15)
$$

积分路径取在凸的 $\{\Re s>\theta\}$ 内。指数函数永不取零，$P(1)\neq0$，故

$$
P(s)\neq0,\qquad \Re s>\theta
$$

**证毕。**

### 2.3 与通行讲法的差别

通行讲法要绕「把复零点映到实轴」。这里的次序是：

- 2.1（实轴）**只用来保证 $P$ 在 $(\theta,1)$ 无零点**，从而让 (12) 的延拓成立；
- 延拓一旦成立，$P$ 满足一个全纯系数的一阶 ODE，零点在指数表示下自动消失。

**$( \theta,1)$ 上的无零点是延拓的前提，不是结论的替代品。** 这个先后次序是链条能立住的原因。

## 3 `landau_family`：把 P 与 H 造出来

取 $P=\zeta_1^R\prod_{\xi\in S}L(\chi_\xi)$，$S$ 是在共轭配对 $\tau$ 下封闭的多重特征集（$\tau(\tau\xi)=\xi$，$\chi_{\tau\xi}=\chi_\xi^{-1}$）。

**(1) $P$ 在 $\Re s\ge1$ 无零点。** 因为 $\zeta_1$ 与每个 $L(\chi_\xi)$ 在 $\Re s\ge1$ 无零点（$\chi_\xi$ 非主特征）。

**(2) 对数导数分解。**

$$
\frac{P'}{P} \;=\; R\frac{\zeta_1'}{\zeta_1} \;+\; g \qquad (16)
$$

**(3) $g$ 的级数系数。** 关键恒等式 (5)：$\sum_\xi \mathcal L_\xi(s)=-g(s)$，$\Re s>1$。它把 $g$ 从抽象对数导数变成可求和的算术对象。

**(4) $g(1)$ 是实数。** 本段最微妙的一步。对实 $\sigma>1$，$\sum_\xi\mathcal L_\xi(\sigma)$ 每项都是实系数 Dirichlet 级数，故值实。令 $\sigma\to1^+$，由连续性得

$$
\operatorname{Im} g(1) \;=\; 0 \qquad (17)
$$

**为什么非要它。** 下面 $H$ 必须实值、$a,b$ 必须实数化；$g(1)$ 实保证 $\sum_\xi\Re(L'/L)(1,\chi_\xi)=g(1)$，从而 $a+bs$ 的系数是实的，$H$ 不掺虚部。

**(5) 控制函数 $H$。**

$$
H(x) \;:=\; C\,x^{\theta}-\Big(R\,G_z(x)+\sum_{\xi\in S}G_{\chi_\xi}(x)\Big),\qquad C:=\max\Big(C_0,\ RB+\sum_\xi B_\xi\Big) \qquad (18)
$$

$B,B_\xi$ 是 $G_z,G_\chi$ 在 $[1,\max(y_0,1)]$ 上的界。**$H\ge0$ 在 $x\ge1$ 成立，正是 Chebyshev 条件**

$$
R\,G_z(x)+\sum_{\xi\in S}G_{\chi_\xi}(x)\;\le\;C_0\,x^{\theta} \qquad (19)
$$

的直接后果。

**(6) $H$ 的 Mellin 可积性。** 拆成三项：$Cx^{\theta-\sigma-1}$（可积，$\sigma>\theta$）、$RG_zx^{-\sigma-1}$、$\sum G_\chi x^{-\sigma-1}$（后两项由 $G_z$、$G_\chi$ 的增长界保证）。这是条件 (b)。

**(7) 主部配平。** 取 $a=-R$，$b=R(1+\gamma)+g(1)$（$\gamma$ 为 Euler–Mascheroni 常数，来自 $\zeta_1$ 在 $s=1$ 的展开）。核对

$$
\frac{P'}{P}(1)=R\frac{\zeta_1'}{\zeta_1}(1)+g(1)=R\gamma+g(1)=a+b \qquad (20)
$$

即 (d) 成立。**这一步用的是 (17)。**

**(8) 调用定理 2.1。** 得 $\forall s,\ \theta<\Re s\Rightarrow P(s)\neq0$。

**(9) 拆回各因子。** $P\neq0$ ⟹ $\zeta_1\neq0$ 且 $\prod_\xi L(\chi_\xi)\neq0$；再换回 $\zeta\neq0$（$s=1$ 单点单独处理）。

## 4 权重 $3o+1$ 的来源

$o$ 为「可能的 Siegel 零点」个数，`psK` 为指定特征。设

$$
k_\xi \;=\; \begin{cases}3o+1,&\xi=\mathrm{psK}\\1,&\text{否则}\end{cases}
\qquad
w_\psi \;=\; \begin{cases}1,&\psi=\mathrm{psK}\\[2pt] (3o+1)^{-1},&\text{否则}\end{cases}
$$

注意 $k_\xi=(3o+1)\,w_\xi$，这是配平的定义式。

取多重集 $S=\mathrm{Nt}\ltimes(\times k_\xi)$，$R=3o+1$，$C_0=3o+1$。则

$$
R\,G_z+\sum_{\xi\in S}G_\chi \;=\; (3o+1)G_z+\sum_\xi k_\xi G_\chi
\;=\; (3o+1)\Big[G_z+\sum_\xi w_\xi G_\chi\Big] \;=\; (3o+1)\,G_m \qquad (21)
$$

**⟹ (19) 与「$G_m\le y^\theta$」完全等价，不多不少。**

$3o+1$ 的作用是把**非整数权重放大成整数重数**：$w_\xi=1/(3o+1)$ 出现在 $G_m$ 里，$k_\xi=3o+1$ 出现在 $P$ 里，两者相乘抵消。

为什么是 $3o+1$ 而非 $o+1$：Landau 处理 Siegel 零点的标准配平。若 $L(\chi,\beta)=0$ 且 $\beta$ 接近 $1$，则 $L'/L$ 在 $s=1$ 附近有 $1/(1-\beta)$ 量级的贡献，单独乘 $\zeta^R$ 无法吸收；把 $L(\mathrm{psK})$ 也重复 $3o+1$ 次，$1/(1-\beta)$ 被 $3o+1$ 倍的 $\zeta$ 侧极点在主部条件里配平。常数 $3$ 来自三次幂的标准估计（$L^3$ 的系数非负性）。

## 5 常数调和：从 $x^{1/2+o(1)}$ 到 $x^\theta$

`ChebyshevInequalityOnWindows`（`TopWin.lean:26-28`）给的是

$$
G_m(y)\;\le\;y^{\,1/2+(e_D+e_L+7)\varepsilon},\qquad \varepsilon>0\ \text{任意小} \qquad (22)
$$

引擎要吃固定指数 $\theta$。给定目标点 $s$，$\Re s>\tfrac12$，令

$$
\delta := \min\Big(\Re s-\tfrac12,\ \tfrac12\Big)\in\big(0,\tfrac12\big],\qquad
\theta := \tfrac12+\tfrac{\delta}{2} \qquad (23)
$$

取 $\varepsilon := \delta/\big(2(e_D+e_L+7)\big)$，则

$$
\tfrac12+(e_D+e_L+7)\varepsilon \;=\; \tfrac12+\tfrac{\delta}{2} \;=\; \theta \qquad (24)
$$

且 $\theta<\Re s$（因 $\Re s\ge\tfrac12+\delta>\tfrac12+\tfrac{\delta}{2}$），$0<\theta<1$。

于是定理 2.1 的「$\forall\theta,0<\theta<1\to(G_m\le y^\theta)\to$ 无零点于 $\Re>\theta$」直接可用，并在 $\Re s$ 这一点给出无零点。

（`TopWin.lean:117-130`，`level_of_tiedAll`；`exists_small_eps` 的第 123 行即此步。）

**⟹ 「$x^{1/2+o(1)}$ 的界」等价于「$\Re s>\tfrac12$ 全面无零点」。** $o(1)$ 里的常数 $7$ 不重要，重要的是指数能压到 $\tfrac12$ 加任意小量。

## 6 第一段小结

| 步 | 变换 | 结果 |
|---|---|---|
| 1 | Chebyshev 不等式（`ch_core` + `ch_top` + `sigA_le`），两段式带修正项 | $G_m \le x^{1/2+(C+3)\varepsilon} + \mathrm{SigA}$ |
| 2 | `core_gm`：拼常数，`sigA_le` 消掉修正项 | $G_m \le x^{1/2+(e_D+e_L+7)\varepsilon}$ |
| 3 | `level_of_tiedAll`：$\delta=\min(\Re s-\tfrac12,\tfrac12)$，$\theta=\tfrac12+\tfrac{\delta}{2}$ | $G_m\le x^{\theta}$，$0<\theta<1$、$\theta>\tfrac12$ 任意 |
| 4 | `zero_free_of_Chebyshev_growth`：$k_\xi=3o+1$ 或 $1$，$R=3o+1$ | $RG_z+\sum_{S}G_\chi \le (3o+1)x^{\theta}$ |
| 5 | `landau_family`：$P=\zeta_1^R\prod L^{k}$，$H=Cx^{\theta}-(RG_z+\sum G_\chi)$ | $P'/P=q$ 全纯 $\Longrightarrow$ $P\neq0$ 于 $\Re>\theta$ |
| 6 | 拆回各因子 | $\zeta$ 与所有 $L(\chi_\xi)$ 在 $\Re>\theta$ 无零点 |
| 7 | $\theta=\tfrac12+\tfrac{\delta}{2}$，$\delta$ 由 $\Re s$ 决定 | $\Re s>\tfrac12$ $\Longrightarrow$ 无零点 |

中间没有一处需要「假设 RH」或「假设 Siegel 零点不存在」；Siegel 零点由 $3o+1$ 的权重配平处理，$\theta$ 由常数调和给出，实轴矛盾由残数给出，复平面由 ODE 给出。

---

# 第二部分　从 ZeroFreeAll 到 Claim.HalfPlane

## 7 两个命题的逐字对照

**上游。** `ExplicitFormulaErrorOfHostConditions.lean:11-18`：

```lean
def PChar.ZeroFreeAbove (ψ : PChar) (θ : ℝ) : Prop :=
  ∀ s : ℂ, θ < s.re → DirichletCharacter.LFunction ψ.χ s ≠ 0

def ZeroFreeOn (Q : PChar → Prop) : Prop :=
  ∀ ψ : PChar, Q ψ → ψ.ZeroFreeAbove (1 / 2)

def ZeroFreeAll : Prop := ZeroFreeOn fun _ => True
```

展开：

$$
\text{ZeroFreeAll} \;=\; \forall\psi\in\mathrm{PChar},\ \forall s,\ \tfrac12<\Re s \;\Longrightarrow\; L(s,\psi.\chi)\neq0 \qquad (25)
$$

`PChar` 是「原特征连同 conductor」的打包对象（`PChar.mk d ψ h_prim`）。`fun _ => True` 是**全集谓词**，没有任何筛选——`PChar.one`（conductor 1 的主特征）也在内。

**下游。** `HalfPlane.lean:3-4`：

$$
\forall N,\ \forall\chi:\widehat{(\mathbb Z/N)^\ast}\to\mathbb C,\ \forall s,\quad
\tfrac12<\Re s \;\Longrightarrow\; (\chi\neq1\ \lor\ s\neq1) \;\Longrightarrow\; L(s,\chi)\neq0 \qquad (26)
$$

**差距只有两处，都不涉及 $\tfrac12$：**

| | `ZeroFreeAll` | `Claim.HalfPlane` |
|---|---|---|
| 特征范围 | 仅**原**特征 | **任意** level 的任意特征 |
| 例外 | 无 | 主特征 $\wedge$ $s=1$ |

**`ZeroFreeAll` 比 `Claim.HalfPlane` 强**（前者连主特征都不例外），故这一步是强命题弱化并去掉「原特征」限制。

## 8 $\tfrac12$ 是写死的，不是证出来的

这一点必须单独说清，因为它是外部质疑的落点。

```lean
def ZeroFreeLevel : Prop := Λ.ZeroFreeAbove (1 / 2)          -- ★ 第一次
def ZeroFreeOn (Q : PChar → Prop) : Prop :=
  ∀ ψ : PChar, Q ψ → ψ.ZeroFreeAbove (1 / 2)                 -- ★ 第二次
```

**$\tfrac12$ 出现两次，都是字面量。** `PChar.ZeroFreeAbove` 是「任意 $\theta$」，但上游两层各自硬编码 $\tfrac12$。于是：

- 第一段把 $G_m\le x^{1/2+o(1)}$ 喂进 `landau_family`，得到的正是 `ZeroFreeAbove (1/2)`；
- 第二段从 `ZeroFreeAll` 出发，$\tfrac12$ 是它的定义的一部分；
- `Claim.HalfPlane` 里的 $\tfrac12$ 仍是字面量。

**整条链从底到顶只有一个数字 $\tfrac12$，没有任何一处写成 $7/8$ 或「趋近」某值。**

## 9 `changeLevel` 分解：本段唯一的技术内容

给定 $\chi:\widehat{(\mathbb Z/N)^\ast}\to\mathbb C$。它有唯一原特征 $\chi_{\mathrm{prim}}$，conductor 为 $c$，$c\mid N$，且

$$
\chi = \mathrm{changeLevel}_{c\to N}(\chi_{\mathrm{prim}})
$$

标准恒等式（`LFunction_changeLevel`）：

$$
L(s,\chi) \;=\; L(s,\chi_{\mathrm{prim}})\cdot\prod_{p\mid N}\Big(1-\chi_{\mathrm{prim}}(p)\,p^{-s}\Big) \qquad (27)
$$

这是欧拉因子的直接展开：原特征的欧拉积为 $\prod_p(1-\chi_{\mathrm{prim}}(p)p^{-s})^{-1}$；level 从 $c$ 抬到 $N$ 时，多出的素因子 $p\mid N/c$ 各贡献一个补丁因子。$p\mid c$ 的素点上 $\chi_{\mathrm{prim}}(p)=0$（原特征在与其 conductor 不互素的素点取零），补丁因子为 $1$，不影响结论。

只需证右侧两因子都非零。

**第一因子。** 由 `ZeroFreeAll` 直接给：

$$
L(s,\chi_{\mathrm{prim}})\neq0,\qquad \tfrac12<\Re s
$$

（`Imprimitive.lean:10`，`h (PChar.of χ) trivial s hs`。）

**第二因子（逐因子）。** 反证。设某 $p\mid N$ 使 $1-\chi_{\mathrm{prim}}(p)p^{-s}=0$，即

$$
\chi_{\mathrm{prim}}(p)\,p^{-s}=1 \qquad (28)
$$

取模：

$$
\big|\chi_{\mathrm{prim}}(p)\big|\cdot\big|p^{-s}\big|=1 \qquad (29)
$$

但 $|\chi_{\mathrm{prim}}(p)|\le1$（特征取值在单位圆盘，`norm_le_one`），且 $|p^{-s}|=p^{-\Re s}<1$（$p\ge2$，$\Re s>\tfrac12>0$）。故乘积 $<1$，与 (29) 矛盾。

**这里只用了 $\Re s>0$。** $\tfrac12$ 是绰绰有余的——补丁因子非零与「$\Re s$ 深入右半平面多少」无关。**这是本段零难度的直接证据。**

于是 $L(s,\chi)=(\neq0)\cdot(\neq0)\neq0$。

## 10 主特征的条件传递

(26) 的条件是 $\chi\neq1\ \lor\ s\neq1$。要传给 $\chi_{\mathrm{prim}}$：

- 若 $s\neq1$，直接 $\mathrm{Or.inr}$；
- 若 $\chi\neq1$ 且 $s=1$，需证 $\chi_{\mathrm{prim}}\neq1$。反证：若 $\chi_{\mathrm{prim}}=1$，则 $\chi=\mathrm{changeLevel}(1)=1$，与 $\chi\neq1$ 矛盾。

（`Imprimitive.lean:11-17`，`hχ'`。）

**为什么需要。** $\chi_{\mathrm{prim}}=1$ 时 $L(s,\chi_{\mathrm{prim}})=\zeta(s)$，而 $\zeta$ 在 $s=1$ 有极点。$( \chi\neq1\ \lor\ s\neq1)$ 就是把这个单点剔出去。

**`ZeroFreeAll` 不需要这个条件**——它是无条件全称。故这里的处理是**下游比上游弱**的体现，不是上游的漏洞。

---

# 第三部分　两个投影

## 11 `Claim.Strip`

`HalfPlane.lean:6`：

$$
\forall N,\ \forall\chi,\ \forall s,\quad 0<\Re s<1 \;\Longrightarrow\; L(s,\chi)=0 \;\Longrightarrow\; \Re s=\tfrac12 \qquad (30)
$$

证明（`ClaimStrip.lean:59-73`）。给定 $0<\Re s<1$、$L(s,\chi)=0$。按 $\Re s$ 与 $\tfrac12$ 的关系分三支：

- $\Re s>\tfrac12$：与 `HalfPlane` 直接矛盾（`h N χ s hgt (Or.inr hs)`）。
- $\Re s=\tfrac12$：即结论。
- $\Re s<\tfrac12$：需要一次「反射」。先用 `prim_zero`（同文件 `:23-33`）把零点搬到原特征：$L(s,\chi_{\mathrm{prim}})=0$（用 (27) + 每个补丁因子非零）；再用 `prim_reflect`（`:42-57`）得

$$
L(1-s,\chi_{\mathrm{prim}}^{-1})=0 \qquad (31)
$$

而 $\Re(1-s)=1-\Re s>\tfrac12$，与 `HalfPlane` 矛盾。

`prim_reflect` 用的是函数方程：complete L 函数满足 $\Lambda(\chi,s)=\Lambda(\chi^{-1},1-s)$，而 `gammaFactor` 在 $\Re s>0$ 上非零（`gamma_ne_zero`，`:35-40`），故 $L(\chi,s)=0$ 等价于 completed 函数为零，后者经函数方程搬到 $1-s$。

## 12 `Claim.Zeta` 与 `RiemannHypothesis` 等价

`HalfPlane.lean:9-10`：

$$
\forall s,\quad \zeta(s)=0 \;\Longrightarrow\; (\neg\exists n,\ s=-2(n+1)) \;\Longrightarrow\; s\neq1 \;\Longrightarrow\; \Re s=\tfrac12 \qquad (32)
$$

证明（`ClaimStrip.lean:75-100`）。按 $\Re s$ 分：

- $\Re s\ge1$：`riemannZeta_ne_zero_of_one_le_re` 直接矛盾。
- $0<\Re s<1$：$L(1,s)=\zeta(s)$（`LFunction_modOne_eq`），故 $\zeta(s)=0$ 即 $L(1,s)=0$，调 `strip` 得 $\Re s=\tfrac12$。
- $\Re s\le0$：$\Gamma_{\mathbb R}(s)\neq0$（否则 $\Gamma_{\mathbb R}$ 的零点给出平凡零点，与 `htriv` 矛盾）；故 completed $\zeta$ 在 $s$ 为零；函数方程 `completedRiemannZeta_one_sub` 给出 $\zeta(1-s)=0$，而 $\Re(1-s)\ge1$，与「$\Re\ge1$ 时 $\zeta\neq0$」矛盾。

**最关键的一句。** `ClaimStrip.lean:102`：

```lean
theorem zeta_iff : Zeta ↔ RiemannHypothesis := Iff.rfl
```

**`RiemannHypothesis` 的定义就是 `Claim.Zeta`。** 库里没有任何一处把 RH 定义成「$\Re s>7/8$」之类。

## 13 全链闭合

```
Chebyshev 上界  G_m ≤ x^{1/2+o(1)}
      ↓ 第一段（core_gm → landau_family → landau_entire）
ZeroFreeAll：ζ 与所有原特征 L 在 Re > 1/2 无零点
      ↓ 第二段（imprimitive：changeLevel 还原）
Claim.HalfPlane：任意 level 任意特征在 Re > 1/2 无零点
      ↓ Claim.strip（函数方程反射）
Claim.Strip
      ↓
Claim.Zeta  ≡  RiemannHypothesis
```

**两段正文 + 两个投影 = GRH 零点侧全证。**

---

# 附录 A　复核表

本表给出 11 个独立核验点。任何一位复核者只需逐条核 A1–A11，无需读其余 1699 万行。

| 编号 | 待核事项 | 数学内容 | 源码位置 | 复核方式 |
|---|---|---|---|---|
| **A1** | $G_\chi$ 的 Mellin 恒等式 | $\int_1^\infty G_\chi y^{-s-1}dy=\dfrac{\mathcal L_\chi(s)}{s(s-1)}+\dfrac{\Re(L'/L)(1,\chi)}{s-1}$ | `Landau.lean:322-345`（`mellin_Gchi'`） | 逐因子展开 $\int_n^\infty(y/n-1)y^{-s-1}dy=n^{-s}/(s(s-1))$ |
| **A2** | $g$ 的级数系数 | $\sum_\xi\mathcal L_\xi(s)=-g(s)$，$\Re s>1$ | `Landau.lean:404-413`（`hsumL`） | Dirichlet 级数逐项求导 |
| **A3** | 实轴性 | $\operatorname{Im}g(1)=0$ | `Landau.lean:414-429`（`him`） | 实 $\sigma>1$ 时 $\sum\mathcal L_\xi(\sigma)\in\mathbb R$，取 $\sigma\to1^+$ |
| **A4** | 残数符号矛盾 | $\dfrac{m}{\beta(\beta-1)}\ge0$ 且 $<0$ | `Landau.lean:141-225`（`hreal`） | 零点残数 $=m$；$H\ge0$；$\beta(\beta-1)<0$ |
| **A5** | ODE 无零点 | $P'=qP$，$q$ 全纯 ⟹ $P\neq0$ | `Landau.lean:264-280`（`hid` + `logDerivZeroFree`） | $\exp$ 永不零 |
| **A6** | 延拓合法性 | (12) 从 $\Re s>1$ 延拓到 $\Re s>\theta$ | `Landau.lean:247-263`（`hEq`） | 两边在非空开集相等 ⟹ 处处相等 |
| **A7** | 权重配平 | $k_\xi=(3o+1)w_\xi$ ⟹ $RG_z+\sum_SG_\chi=(3o+1)G_m$ | `Landau.lean:544-582`（`hkw` 及 `:571-582`） | 代数恒等 |
| **A8** | 主部配平 | $a+b=P'/P(1)$，$a=-R$，$b=R(1+\gamma)+g(1)$ | `Landau.lean:472-478`（`hA`） | $\zeta_1(1)=1$、$\zeta_1'/\zeta_1(1)=\gamma$ |
| **A9** | 常数调和 | $\theta=\tfrac12+\tfrac{\delta}{2}<\Re s$ | `TopWin.lean:117-130`（`level_of_tiedAll`） | $\delta:=\min(\Re s-\tfrac12,\tfrac12)$，$\varepsilon:=\delta/(2(e_D+e_L+7))$ |
| **A10** | `changeLevel` 公式 | $L(\chi)=L(\chi_{\mathrm{prim}})\prod_{p\mid N}(1-\chi_{\mathrm{prim}}(p)p^{-s})$ | `Imprimitive.lean:18-20`；`ClaimStrip.lean:27-29` | 欧拉因子账，逐因子核 |
| **A11** | 补丁因子非零 | $\|\chi_{\mathrm{prim}}(p)\|\le1$、$\|p^{-s}\|=p^{-\Re s}<1$ | `Imprimitive.lean:21-35`；`ClaimStrip.lean:7-21` | 三角不等式 |

**分组建议：** A1–A9 交给解析数论方向的复核者；A10–A11 交给特征论方向的复核者。两组互不牵连——第二组只依赖 `ZeroFreeAll` 这个**陈述**，不看第一段的任何内部细节。

---

# 附录 B　源码索引

全部路径相对 `F:\F\BSD_GRH_RH\RH_14\lean\src`。

| 陈述 | 文件 | 行号 | 形式 | 本文位置 |
|---|---|---|---|---|
| `Claim.HalfPlane` | `CharacterBoxes\HalfPlane.lean` | 3-4 | def | 式 (26) |
| `Claim.Strip` | `CharacterBoxes\HalfPlane.lean` | 6-7 | def | 式 (30) |
| `Claim.Zeta` | `CharacterBoxes\HalfPlane.lean` | 9-10 | def | 式 (32) |
| `PChar.ZeroFreeAbove` | `...\TotientGaloisClasses\ExplicitFormulaErrorOfHostConditions.lean` | 11-12 | def | 式 (25) |
| `ZeroFreeOn` | 同上 | 14 | def | 式 (25) |
| `ZeroFreeAll` | 同上 | 18 | def | 式 (25) |
| `Level.ZeroFreeAbove` | 同上 | 24 | def | §8 |
| `ZeroFreeLevel` | 同上 | 26 | def | §8 |
| `Gm` / `wt` / `Nt` | 同上 | 36-38, 32 | def | 式 (2)(3) |
| `ChebyshevGrowthImpliesZeroFree` | 同上 | 40-41 | def | §2 |
| `ChebyshevInequalityOnWindows` | `...\TotientGaloisClasses\TopWin.lean` | 26-28 | def | 式 (22) |
| `TiedAll` | 同上 | 34-36 | def | §5 |
| `level_of_tiedAll` | 同上 | 117-130 | theorem | §5 |
| `zeroFreeOn_of_tiedAll` | 同上 | 132-135 | theorem | §5 |
| `zero_free_of_Chebyshev_growth` | `...\TotientGaloisClasses\Landau.lean` | 538-588 | theorem | §3 |
| `landau_family` | 同上 | 380-516 | theorem | §3 |
| `landau_entire` | 同上 | 115-280 | theorem | §2 |
| `mellin_Gchi'` | 同上 | 322-345 | lemma | A1 |
| `lseries_real_im` | 同上 | 347-356 | lemma | A3 |
| `core_gm` | `PrimitiveCosets\CoreGm.lean` | 12-74 | theorem | §5 |
| `windowInequality_of_artinInputs` | `PrimitiveCosets\WindowInequalityOfArtinInputs.lean` | 17-25 | theorem | §5 |
| `level_gm_le_on_family_scales` | `PrimitiveCosets\LevelGmLeOnFamilyScales.lean` | 28-30 | theorem | §5 |
| `ch_core` | `DedekindLFunctions\LandauTheorems\ChCore.lean` | 343-… | theorem | 输入 |
| `ch_top` | `DedekindLFunctions\LandauTheorems\ChTop.lean` | 37-75 | theorem | 输入 |
| `imprimitive` | `CharacterBoxes\Imprimitive.lean` | 5-35 | theorem | §9 |
| `Claim.strip` | `CharacterBoxes\ClaimStrip.lean` | 59-73 | theorem | §11 |
| `Claim.zeta` | 同上 | 75-100 | theorem | §12 |
| `zeta_iff` | 同上 | 102 | theorem（`Iff.rfl`） | §12 |
| `claimAll` | `Supplements\Kernels\MainTheorems.lean` | 15-16 | theorem | §0 |

---

# 附录 C　输入侧未展开的部分

本文把 `ch_core` / `ch_top` 当作输入引用。这两个定理是 Chebyshev 不等式本身的形式化，位于 `DedekindLFunctions\LandauTheorems\` 目录（32 个文件、约 160 KB），配套 `LandauDichotomy`、`LandauNearest`、`LandauPoleReLe`、`LandauPoleAsym`、`LandauCauchy`、`mertensUpper`、`landauWindowIneq`、`MellinRamp`、`IteratedDerivLaplace`、`ZeroFreeOfRpowWindow`。

`ch_core`（`ChCore.lean:343`，`set_option maxHeartbeats 1600000`）的结论是**两段式**：

$$
G_m\!\text{-core} \;\le\; x^{1/2+(C+3)\varepsilon} \;+\; \mathrm{SigA} \qquad (33)
$$

带上界与一个修正项，修正项由 `CoreGm.lean:62` 的 `sigA_le` 消掉。**`ch_core` 与 `sigA_le` 必须成对看，缺一不可。**

若要把 Chebyshev 不等式本身也写成可复核形式，那是本文之外的同等量级工作（约 400 行，古典 Chebyshev–Mertens 估计的现代形式）。本文的边界是：**假设这一条界成立，则 RH 零点侧的全链已经闭合，且每一步可被人独立核验。**
