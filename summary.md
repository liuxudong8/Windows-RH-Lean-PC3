# RH / QRH / BSD 项目阶段总结（2026-12-14）

**性质**：外部进展核查与自我重定位。本轮**不产生新证明**，只做三件事：把外部三条声明的范围划清、把自家每条线的定位重新对准、把已经过期的口径逐条列出待改。

**范围声明**：对 OpenAI 那批手稿，只读了公开摘要、仓库说明与第三方核查记录，**未逐篇核验**；对 Alpöge / Sernau 的 Lean 归档，只做过静态扫描（`_rh14_zeroside/09`），**未通读**。本文所有"命题范围"判断都以公开文本为依据，不构成对证明正确性的裁定。

---

## 0. 一句话判词

**数学层薄，方法层厚。数学内容会被超越（本轮被超越两次），检验能力不会。**

---

## 1. 外部三条进展，各自的确切范围

### 1.1 BSD（OpenAI，2026-10-06）

- **规模**：722 篇手稿 / 372 组。其中两篇为 BSD：`Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank`、`The Selmer converse for elliptic curves at every prime`。
- **命题**（OA1 Thm 1.1）：设 $E/\mathbb{Q}$，$q$ 为任意素数；若 $s_q(E)\in\{0,1\}$，则
  $$r(E)=a(E)=s_q(E),\qquad \#\mathrm{Sha}(E/\mathbb{Q})<\infty,$$
  且首项公式成立。$s_q$ 是 full $q$-power Selmer 群 $\mathrm{Sel}_{q^\infty}$ 的 $\mathbb{Z}_q$-余秩。
- **边界一（秩墙）**：$r\le\mathrm{corank}$ 恒成立（$E(\mathbb{Q})\otimes\mathbb{Z}_q\hookrightarrow \mathrm{Sel}_{q^\infty}$），故假设本身已锁 $r\le1$。**秩 ≥2 不可能满足前件**——不是技术省略，是假设里没有它们的位置。
- **边界二（曲线墙）**：还须存在某素数 $q$ 使 $s_q\le1$。若某 $p$ 上 $\mathrm{Sha}[p^\infty]$ 有正余秩，则 $s_p\ge2$，该曲线出框。
- **全局有限性的挂靠**：OA1 用单个 $q$ 断言整个 $\mathrm{Sha}$ 有限，其秩与有限性两条注明引自姊妹篇（every prime）。准确读法：**在余秩假设覆盖的曲线集合内，全 $\mathrm{Sha}$（所有素数分量）有限**——不是"$\mathrm{Sha}$ 对所有曲线有限"。
- **新意在哪里**：不在"$\mathrm{Sha}$ 有限"（秩 ≤1 的有限性 Kolyvagin 1989 已有，模性已定理化），而在 (i) **方向**——由 Selmer 余秩反推解析秩，不需预设解析侧；(ii) **常数**——首项公式在所有奇素数处的精确赋值（2-primary 由第三篇供给）。
- **核查状态**：无独立人审；372 组中 235 组给出 Lean 链接，BSD / Hodge / Kakeya 一组没有；审核栏 `unchecked`；10-07 因符号错误撤回 3 篇（非 BSD）。Sarnak："在人审之前我不叫它定理"。
- **已被消费**：arXiv:2612.02859（Colliot-Thélène–Skorobogatov，12-01）直接当黑箱，推出 K3 曲面 Hasse 原理首批无条件情形；arXiv:2610.09370 用于孪生素数曲线族。这是最值得注意的信号——它在事实上正在被数学界使用，尽管没人审过。
- **配套**：Goldfeld 型密度结果（二次扭的密度 1 集合）。这是**密度陈述**，不是逐条曲线。

### 1.2 RH / GRH for Dirichlet L（Alpöge–Claude 2026-11-20；Sernau 重写 11-25）

- **原始**：175,187 个 Lean 文件、约 1740 万行。
- **11-21**：Lean FRO + Mathlib Initiative 认证陈述与证明；Sutherland 全量编译、多内核（nanoda、con-leche、lean4lean）复检；五条主定理只依赖 `propext` / `Classical.choice` / `Quot.sound`。
- **11-25**：Sernau 等重写，约 30 万行（含注释 47.7 万）、803 文件，成为社区主干。
- **状态**：**无人通读**。这是唯一还没被拿掉的那一层。
- **关键更正**：**(M) 已由重写闭合**。Alpöge 164 页手稿自承 (M) `is not proved here`；Sernau 版与 Theorem C 比对后主项 $h\ge0$ 掉出，剩下 $m\cdot rem$ 的上界即 (M)，成为推论。$x^{-1/2}$ 来自 $\theta$-lift 链中 $m\asymp\sqrt{x}$ 的倒数（"Since $m\ge\sqrt{x}$, this gives $R(x)\le x^{-1/2+\varepsilon}$"）；**$m$ 是一个计数，不是被夹逼的自由量**。

### 1.3 ERH（OpenAI，2026-12-12）

- 12 篇新稿，含所有数域 Dedekind $\zeta$ 的扩展 RH（$\Re s>7/8$ 无零点）；形式化陈述通过机器检查（Sutherland）。作者自警：机器只确认写下来的命题，不确认命题等于论文主张。

---

## 2. BSD 侧的重新对账

### 2.1 正向 / 逆向

| 方向 | 内容 | 我们的状态 |
|---|---|---|
| **正向**（解析→代数） | $2^{r}\le\#Sel_2$、Kolyvagin（$L\ne0\Rightarrow r=0$）、descent 正合列、$\mathrm{Sha}$ 有限 | **全部 axiom**（`sel2_rank_bound`、`kolyvagin_descent_bound`、A7） |
| **逆向**（代数→解析） | $r\Rightarrow L^{(r)}(1)\ne0$ 且 $>0$，即**排除更高阶消失** | **真定理 + 逐曲线机器闭证**：37a1 走 $L'(E/K,1)=L'(E,1)L(E^5,1)$ 两因子区间算术；389a1 走 $L''/2\in[0.75837,0.76026]$ |

要点：两方向均不经 Gross–Zagier 的 Heegner 点机制（`BSD/Main.lean:307`）。**例外必须标出**：通用对称框架中秩 1 分量仍吃 K–GZ（`BSD/Positivity/Positivity.lean:69`），秩 2 的 $L''\ne0$ 不需要（同文件 :216）。**逐曲线支线与通用支线的口径不可混用。**

### 2.2 覆盖判定

- **37a1 / $K=\mathbb{Q}(\sqrt5)$**：$\#Sel_2=2$ ⟹ 余秩 1 ⟹ 落在声明框内。经 Artin 分解 $E(K)=E(\mathbb{Q})\oplus E^5(\mathbb{Q})$ 可搬运，因此本条的 axiom 债可压到一条具名 gate。
- **389a1**：$\#Sel_2=4$、$SelDim=2$ ⟹ 余秩 2 ⟹ **框外**；且扭不到低余秩（$\mathrm{Sha}$ 有限性不随二次扭传递）。

### 2.3 "$\mathrm{Sha}$ 有限"的三档强度

| 强度 | 内容 | 我们有什么 | 声明是否覆盖 |
|---|---|---|---|
| (a) $\mathrm{Sha}[p^\infty]$ 有限 | $p$-分量有限 | `sha11_finite_389`（$p=11$，文献定理挂账 + 组合真证） | 否（余秩 2） |
| (b) $\#\mathrm{Sha}[p]$ 的阶 | 具体数值 | `sha11_order_one_389`、`sha2_order_one_389`（各 $=1$） | 否（公式中 $\#\mathrm{Sha}$ 是未知量） |
| (c) 整个 $\mathrm{Sha}$ 有限 | 所有 $p$ 同时 | 只有 37a1/K 的 `ShaFiniteEK`，整条挂账 | 是（秩 ≤1 内） |

**有限性是二阶结论，阶是一阶结论。** 我们最强的东西是阶；声明给的是有限。因此"$\mathrm{Sha}$ 有限没用"不成立：(b) 无替代品，(a) 在余秩 2 无替代品，(c) 一直是租的。

### 2.4 结论

**不是落后。** 正向一直是租来的那一半，逆向是自证的那一半。声明若成立，租约变便宜（13 条 axiom → 1 个 gate），不是资产作废。代价照实说：37a1/K 那条线的数学意义会进一步压到"形式化 + 逐曲线无假设闭证"这一层——不是新增损失，是它原本的定位。

### 2.5 动作

1. 新增 `BSD/LowCorankGate.lean`：一条 `axiom bsd_low_selmer_corank`，provenance 写全（仓库 / 日期 / 组号 / `unchecked` / Sarnak 表态），并证 `weak_BSD_37a1_of_low_corank`。**不退役原 axiom**，保留 descent 正合列作第二条独立路径。
2. 389a1 提到前台：对外表述由"我们做了弱 BSD"改为"rank ≤1 的机器核验 + rank 2 的可计算层"。
3. G1（389a1 秩 2 的整体 $\mathrm{Sha}$ 有限）依旧开放，且结构上不可达于该声明。
4. 下一处有判别力的目标：$\#\mathrm{Sha}$ 非平凡的曲线（`rank2_status.md` G9），而非继续"证明 $\mathrm{Sha}$ 有限"。

---

## 3. QRH 侧的重新定位

### 3.1 目标层已死两次

K-GRH 是 §1.2 的 GRH 与 §1.3 的 ERH 的共同特例，**比两者都弱**。作为"证 K-GRH"，价值为零。且 Lean 侧我们是骨架（`bgs3_pair_expansion`、`bgs5_khat_fourier_supp` 仍欠），对方是全库 kernel 通过。继续在此靶上跑，等于用 0.1% 的进度复现一个已交付的成品。

### 3.2 资产层三条不动（与 RH 真伪、与 (M) 均无关）

1. **7/8 判决（定理级排除）**：受证类 $2\lambda\le1$ 内 $C_\eta\ge C_{MT}=1.3274993$，7/8 需 $C\le1.125$，缺口 15%（CCLM Cor.14）。这是"此路不通"的记录；**被别的路证成 7/8 只是确认它，不推翻它**。
2. **$Q(0)\ge1$ 判负**：$Q(0)=\int\eta^4=\int f^2\ge1$（等号仅 uniform），故对 $\zeta_K=\zeta\cdot L(\chi_5)$ 的并集，$2-C_{MT}(f)-Q(0)(f)\le0$ 恒成立——二阶矩方法对乘积 $L$ 函数彻底失效。
3. **跨族配对显式公式（定理 3.1′）**：$\zeta$ 与 $L(\chi_5)$ 零点跨族配对，主项 $f(0)$，素项被 $O(x^{-1/2})$ 消去（$\sup\left|\sum_p \chi_5(p)/\sqrt{p}\right|\le2.457$，$X\le5\times10^6$）。**证据强度：自证 + 数值，无外部核验。**

### 3.3 承重点审计：局部真 / 全局越界

`_rh14_zeroside/09` 的全局结论（"全库 175,190 个文件没有一处从 $\zeta$ 的算术性质推出 $1/2$"）**不成立**，且失效模式与 `stage_4_summary` P.5 记录的完全一致：`**` 通配只匹配一层，0 命中被当成不存在。

- **保留局部**：`LipschitzWeightAndMinimum.lean:522-526` 的 `proposition_size_bound` 内容确实只是 $(\tfrac12+\varepsilon)+(\tfrac12-\varepsilon)=1$，那一步是空的。
- **保留判据**：**参数能否 $\simeq$ 某个 `Finset` 落地 ⟹ 结构量；只有夹逼 ⟹ 自由量。** 按此判据，Sernau 版的 $m$ 是 $\theta$-lift 链的计数，是结构量 ⟹ **M0 已被对方完成**。
- **卖点变更**：承重点审计的价值从 1 降到 0.5。这不是"别人抢了我们的活"，是我们的判据被别人用上了，而且用对了。

### 3.4 动作

**搬件，不重造**：Landau 型单边引理（区间版）、两尺度恒等式与 $rem$ 归一化、Stepanov 型辅助函数与 $\theta$-lift 计数（$m\ge\sqrt{x}$）。理由：搬运已走通两次——`SylvesterInertia` 356 行原样搬入（30 条声明、olean 1.06 MB）、`DirichletLZeroWindow` 抽成零依赖模块后把 `zerosLChi5_bounded_finite` 从 axiom 降为零公理定理。

---

## 4. 待改口径清单（文档层硬伤）

1. **`stage_4_summary.md` S.2**：「论文自承 (M) `is not proved here`」——**过期**，(M) 已闭合。三层可信度拆分为两层：kernel-checked / 未通读。
2. **`stage_4_summary.md:32` 与 `QRH.lean` docstring**：「当前形式化目标：K-GRH」「主定理 S7.1 骨架」——**过期**，应改为"以 K-GRH 为测试床，产出方法边界与承重点审计"。
3. **`QRH_summary.md` 31–32 行**（"$A\to1$ 远强于 $A\le1.125$，干到 1 一次性打通 7/8"）与同文件 49 行（"$A\to1$ 是平凡极限，$\Sigma/N\to0$ 只说明界退化为空话，不给信息"）、27 行（"1 也低于 1.3275，不是受证类内的极限"）**直接矛盾**，且 31–32 是错的一侧。应删除或标注为"已排除的伪目标"。
4. **`BSD/ExclusionReduction.lean:18`**：「消失层（ord ≥1，分量 Kolyvagin 逆否，定理级）后，排除层 ⟺ $L'(E/K,1)\ne0$」——把正向工具写进逆向模块的说明。应改为两段式：**消失层由正向供给，排除层由区间算术供给**。
5. **`_rh14_zeroside/09`**：全局结论降级为局部结论，并补记扫描器能力边界。

---

## 5. 数学与方法意义

### 5.1 数学层

**正面约 1.5 条：**

- **$n\le m$ 完全闭包判据**：设 $[K:\mathbb{Q}]=m$、秩 $n$，则完全闭包（两侧秩等式 + 两侧 $\mathrm{Sha}$ 有限）$\iff$ 存在全 1 分配 $\iff n\le m$；$n>m$ 必有分量秩 ≥2。这是一条**难度守恒律**：把"哪些情形本质上是新的"变成可判定的组合条件。
- **跨族配对显式公式**（定理 3.1′）——待外部核验，不计入"已验证"。

**否定 2 条：**

- 7/8 在受证类内被定理级排除（定量；边界紧：数值 $A$ 饱和 1.3078 与 $C_{MT}$ 差 1.5%）。
- $Q(0)\ge1$ 导致乘积 $L$ 函数的 Hilbert 空间不等式恒不成立。

**其余为已知结果的实例化**：37a1/K 弱 BSD 是 GZ–Kolyvagin 特例（且我们绕开 GZ 走区间算术）；389a1 秩 2 是 LMFDB 既有事实；$\#\mathrm{Sha}[11]=1$ 与 LMFDB 的 $\#\mathrm{Sha}=1$ 一致，我们只是换了路径。

**保留声明**：$n\le m$ 判据未做文献检索，可能是 folklore；至少是"可引用的精确版本"，不必然是"首次发现"。

### 5.2 方法层（六条，均有实证）

1. **可审计残债记账**：未证分 A（口径占位）/ B（数值钉死）/ C（数学钉死）/ D（可消除）四类，每条 axiom 配升级路径，`#print axioms` 端到端实测，产出"还剩几条、各是什么性质"的有限清单。
2. **假前提捕捉**：`OmegaReg389 := 0` 与 $0.759291598\le\Omega\cdot Reg$ 合取展开为 `False`，整链由假推出、回执干净、零信息（教训：**axiom 不检查可满足性；回执干净 ≠ 有信息**；补救 `anchor_consistent_389`）；`lfun_dirichlet_series` 在 $0<\Re s\le1$ 为假（级数只在 $\Re s>1$ 收敛）；`khat_lipschitz` 在原闭式下因 $u=\pm\sqrt2/(2\pi)$ 除零为假。
3. **环债识别**：Lean import 单向性迫使已真证的定理降级为 axiom；诊断并断开（SelmerLayer 下沉 + ℚ 侧秩真证）。
4. **计算信任与数学假设分账**：161 条 `native_decide` 单列，并给出可独立复核形式（$1017^{801}\cdot10^{60}<1250^{801}$）。
5. **口径先于证明**：$\delta=\log(T/2\pi)/(2\pi)$ 而非 $\log T/2\pi$（差 15.6%，系统性压掉 27% 的超出量）；$N_L$ 的 $\log q$ 线性项（$\zeta$ 口径误用产生 $\sim10^5$ 伪主项）；$f_0$ 支撑截断（否则 $\int|f_0|=\infty$，Bochner 归 0，真证空洞）。**形式化的第一杀手是陈述错，不是证明难。**
6. **审别人的证明**：把 1740 万行的承重点定位到一行恒等式，并提炼"结构量 vs 自由量"判据；同时记录自己失效的边界。

### 5.3 元结论

真正的产品不是定理，是一个可反复使用的动作：**给定一份巨型形式化产物（自己的或别人的），定位承重点、判断哪一步是空的、哪个参数是自由量、哪条假设不可满足，并压成有限清单。** 证明产能已过剩、检验产能严重不足；这个动作会随产物增多而增值。

### 5.4 只留三件 / 该扔三件

**留**（三件都不依赖任何未验证声明为真）：

1. $n\le m$ 完全闭包判据；
2. `BSD_axiom_audit.md` 那套记账法 + 假前提检测；
3. `_rh14_zeroside` 的承重点定位法，**连同它自己犯的错一并留档**。

**扔**：

1. S7.1 作为"证 7/8"的机器（类内被 CCLM 排除，类外被 ERH 覆盖）；
2. 37a1/K 那 13 条 axiom 的原路复现（留一条 gate 即可）；
3. "证明 $\mathrm{Sha}$ 有限"作为目标本身（秩 ≤1 早有主，秩 ≥2 买不到）。

---

## 6. 证据来源

- OpenAI 手稿与审核状态：仓库 `openai/math`；`Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank` PDF；第三方核查记录（felloai）。
- 使用与消费：arXiv:2612.02859；arXiv:2610.09370；澎湃新闻 2026-10 报道。
- Alpöge / Sernau：alpo.ge/remark.pdf；github.com/lsernau/grh-lean；Sutherland 验证页（math.mit.edu/~drew/shortgrh/）；M. Rubinstein《An Outline of the Shortened Proof of the Riemann Hypothesis》；arXiv:2612.09198；arXiv:2612.08225（Riemann Proof Atlas）。
- ERH：2026-12-12 发布的 12 篇稿；澎湃新闻 2026-12 报道。
