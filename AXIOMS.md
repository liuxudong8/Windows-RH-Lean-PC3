# AXIOMS — 全库信任账（源码级）

**欠账 615 条**：手写假设 349 / 编译期计算 127 / 退化证明 133 / 退化定义 6（不含 818 个快照与变体文件里的 4304 条）。

生成命令：`python lia.py --emit-axioms .`　生成时 HEAD：`8066adab`
（HEAD 只是地点标记：本文件自身不在那个提交里，认源码以清单 sha256 为准）
扫描：1271 个 `.lean` 文件，清单 sha256 `81cd88bca0c57738e892bd5247be683b5293ac8025131074df1240b359cc145e`
生成时间：2026-12-19T07:31:52

## 这张表是什么，不是什么

它是**源码级文本扫描**：去掉注释与字符串字面量之后，逐行数四类结构。不跑 `lake`、不需要 Mathlib 的 oleans、不需要知道你的 toolchain——拿到源码的人都能复算出同样的数字。

它**不是**命题的真假检查，也**不是** `#print axioms` 的闭包计数。闭包要看某条定理实际依赖了哪些公理，那是另一个更强的测量：`python lia.py -t targets.txt`。两套数字不必相等，相等才该怀疑。

四档的定义：

- **手写假设**：`axiom` / `constant`（无 `:=` 的 `opaque`）——把命题当输入收下
- **编译期计算**：`native_decide` 一族——信任编译器，不是信任证明
- **退化证明**：`sorry` / `admit`——命题没被证，只被跳过
- **退化定义**：`:= 0 / True / trivial …` 常量冒充结构（启发式，需 elaboration 确认）

另有 `propext` / `Classical.choice` / `Quot.sound` 三条标准逻辑公理，凡用了经典逻辑的命题都带它们，不计入下表，也不值得逐条列。

## 汇总

最后一列是快照与变体：`archive/`、`_old_scratch_*/`、`20261007_*/`、`2026-12-15/` 这类整树副本，加上 `_before_*`、`_v10` 这类同名变体文件。本仓库两者都留了很多，所以同一行公理会在多个文件名下各数一次；**读欠账只看前五列**，最后一列只说明为什么总数比欠账大。每个被排除的文件连同它的条数都列在附录 B 里——没有藏东西，只是不放进头条数字。

| 目录 | 文件 | 手写假设 | 编译期计算 | 退化证明 | 退化定义 | 快照（文件/条） |
|---|---|---|---|---|---|---|
| `(root)/` | 99 | 0 | 0 | 14 | 0 | — |
| `A5CharQ5/` | 0 | 0 | 0 | 0 | 0 | 567 / 536 |
| `BSD/` | 203 | 325 | 127 | 3 | 1 | 15 / 198 |
| `OrderPreservingBijection/` | 144 | 16 | 0 | 115 | 4 | 55 / 1631 |
| `QRH/` | 3 | 8 | 0 | 0 | 1 | 70 / 100 |
| `_probe/` | 4 | 0 | 0 | 1 | 0 | — |
| `archive/` | 0 | 0 | 0 | 0 | 0 | 111 / 1839 |
| **合计** | **453** | **349** | **127** | **133** | **6** | **818 / 4304** |

**欠账 = 615 条**（453 个现行文件）。含历史快照共 4919 条 / 1271 个文件。

## 手写假设（349）

> `axiom` / `constant`（无 `:=` 的 `opaque`）——把命题当输入收下
>
> 另有 1451 条位于历史快照中，不计入本表，见附录 B。

| 位置 | 名称 | 内容 | 作者注释 |
|---|---|---|---|
| `BSD/EulerSystem.lean:45` | `Curve389a1` | Curve389a1 : Type | 389a1 曲线标记（最小模型 [0,1,1,−2,0]：y² + y = x³ + x² − 2x，N = 389，rank 2。 注：早期记录曾误用 y²+y=x³−x²−2x+1，已于 2026-10-13 纠错（kato_framework_check.md）。 2026-12-17：声明位置从 B-4 挪到 B-0——`Rank` 的定义要引用它做 (389a1, ℚ) 的口径钉死。 |
| `BSD/EulerSystem.lean:49` | `Corank` | Corank (E : Type) (K : Type) (p : ℕ) : ℕ | corank_{ℤ_p} Sel_{p^∞}(E/K_cyc)：Iwasawa 侧 Selmer 群在 K_cyc = K 的 cyclotomic ℤ_p-扩张上的 ℤ_p-corank（抽象为 ℕ）。 |
| `BSD/EulerSystem.lean:53` | `legacyRank` | legacyRank (E : Type) (K : Type) : ℕ | *旧账本秩函数**（除 (389a1, ℚ) 之外一律挂账）。2026-12-17 由原 `axiom Rank` 拆出： 它现在只负责"其余情形"，(389a1, ℚ) 那一个点由下面的 `Rank` 定义钉到真对象上。 |
| `BSD/EulerSystem.lean:81` | `Lambda` | Lambda (E : Type) (K : Type) (p : ℕ) : ℕ | λ_p(E/K)：Iwasawa 不变量（Sel_{p^∞} 在 K_cyc 上的增长）。 |
| `BSD/EulerSystem.lean:86` | `control_corank` | control_corank (E : Type) (K : Type) (p : ℕ) : Corank E K p = Rank E K + Lambda E K p | *Greenberg 控制定理**：corank_{ℤ_p} Sel_{p^∞}(E/K_cyc) = rank E(K) + λ_p。 前提：E ordinary at p ∧ E[p] 的 K_cyc-不变子群平凡（389a1/p=2 满足： good ordinary，2 ∤ 389）。 |
| `BSD/EulerSystem.lean:90` | `OrdinaryAt` | OrdinaryAt (E : Type) (p : ℕ) : Prop | E 在 p 处 ordinary（good reduction ∧ p 不整除某些模系数常数）。 |
| `BSD/EulerSystem.lean:97` | `EulerSystemRankOne` | EulerSystemRankOne (E : Type) (K : Type) (p : ℕ) : Prop | rank-1 可除性欧拉系存在：Kolyvagin 素数集 𝒫 上的族 {c_ℓ}， c_ℓ ∈ H¹(ℚ(μ_ℓ), T_p(E))，满足 norm 相容性与可除性 v_p(c_ℓ) 条件 （Rubin/Howard 框架）。 |
| `BSD/EulerSystem.lean:100` | `Sha_p` | Sha_p (E : Type) (K : Type) (p : ℕ) : Type | Ш[p](E/K)：p-挠层（抽象类型，descent 序列第三项）。 |
| `BSD/EulerSystem.lean:101` | `Sha_p_group` | Sha_p_group (E : Type) (K : Type) (p : ℕ) : AddCommGroup (Sha_p E K p) | — |
| `BSD/EulerSystem.lean:103` | `Sha_p_fintype` | Sha_p_fintype (E : Type) (K : Type) (p : ℕ) : Fintype (Sha_p E K p) | — |
| `BSD/EulerSystem.lean:111` | `kolyvagin_descent_bound` | kolyvagin_descent_bound (E : Type) (K : Type) (p : ℕ) | *Kolyvagin 下降**（rank 1，Rubin 1991 / Howard 2004）：可除性欧拉系 ⟹ \|Ш[p]\| ≤ p^k（k 与 Kolyvagin 导子的指数相关）。 注：389a1 rank 2 无此界（盲区，见 `kolyvagin_rank2_blind_389a1`）。 |
| `BSD/EulerSystem.lean:119` | `KatoClassNonzero` | KatoClassNonzero (E : Type) (K : Type) (p : ℕ) : Prop | Kato 欧拉系 z_K ∈ H¹(ℚ, T_p(E)) 的非零性（Kummer 像非零； 对 CM-free 曲线 ⟺ L_p(E, ·) 的某特殊值非零）。 |
| `BSD/EulerSystem.lean:124` | `kato_corank_bound` | kato_corank_bound (E : Type) (K : Type) (p : ℕ) | *Kato 型 corank 界**（Kato 2004）：ordinary + z_K ≠ 0 ⟹ corank_{ℤ_p} Sel_{p^∞}(E/K_cyc) ≤ rank_ℤ E(K)。 389a1 核验：rank 2 ⟹ L(E,1) = 0 ⟹ z_K 强条件不满足（corank ≤ rank 平凡）。 |
| `BSD/EulerSystem.lean:170` | `K389a1` | K389a1 : Type | K = E[2] 分裂域（ℚ(β)，β = 2θ，θ 是 4x³+4x²−8x+1 的根； G = x³+2x²−8x+2，Disc = 1556，O_K = ℤ[β]；Probe389 三次域复算）。 |
| `BSD/EulerSystem.lean:175` | `not_ordinary_389a1_2` | not_ordinary_389a1_2 : ¬ OrdinaryAt Curve389a1 2 | *389a1 在 p = 2 非 ordinary**（a₂ = −2 恒偶 ⟹ 2 \| a₂ ⟹ ordinary 条件 a_p ≢ 0 mod p 失败）。 OrdinaryAt 在 mathlib 无结构定义，故以 axiom 挂账（数学事实可由有限域点计数真证化）。 影响：Greenberg 控制定理在 p = 2 前提不成立，λ₂ 挂账（lambda2_389a1_eq_zero）比 B-4 所述更独立。 |
| `BSD/EulerSystem.lean:178` | `rank_389a1` | rank_389a1 : Rank Curve389a1 K389a1 = 2 | 389a1 秩 2（LMFDB，生成元 (0,0), (1,0)）。 |
| `BSD/EulerSystem.lean:182` | `kolyvagin_rank2_blind_389a1` | kolyvagin_rank2_blind_389a1 : ¬ EulerSystemRankOne Curve389a1 K389a1 2 | *389a1 rank 2：Kolyvagin 欧拉系盲区**（界 (0,0) 平凡； Kolyvagin 下降方法要求 rank = 1）。 |
| `BSD/EulerSystem.lean:188` | `lambda2_389a1_eq_zero` | lambda2_389a1_eq_zero : Lambda Curve389a1 K389a1 2 = 0 | *B-4：λ_2(389a1) = 0 锚点（axiom）**。 已知结果未覆盖：Skinner–Urban 覆盖 analytic rank 0/1 的 ordinary 情形； p = 2 有 2-adic 困难；rank 2 未覆盖。无欧拉系支撑（盲区）⟹ 直接挂账。 （若未来有 rank 2 欧拉系/新数学输入，B-3 升级使此锚点变为定理。） |
| `BSD/ExclusionReduction.lean:158` | `zeroOrderE_eq_one_of_lprime_ne_zero` | zeroOrderE_eq_one_of_lprime_ne_zero : LPrime.lprime1 ≠ 0 → BSD.Stage2.zeroOrderE = 1 | 秩 1 反向（ℚ 侧）的 ord 级桥梁：L′(E,1) ≠ 0 ⟹ ord₁ L(E) = 1。 依据：L(E,1) = 0 由根数 ε(E) = −1 的函数方程给出（定理级， `BSD.Stage2.rootNumberE_eq_neg_one`），中心值零 + 一阶导数非零 ⟹ 一阶零点（局部幂级数 / Taylor 展开）。 前件 `lprime1 ≠ 0` 由 `BSD.LPrime.lprime1_pos`（真定理）逐曲线 |
| `BSD/ExclusionReduction.lean:181` | `analytic_rank_K_eq_zero_order` | analytic_rank_K_eq_zero_order : BSD.analyticRank BSD.Curve37a1 BSD.KFive = BSD.Stage2.analyticZeroOrder | 声明层桥：Main 的解析秩 = Stage2 的解析零点阶（同一数量， Stage2 注释 "BSD interpretation: analyticRankK = analyticZeroOrder" 的形式化）。Main.analyticRank 与 Stage2.analyticZeroOrder 各自声明 为"解析秩(E/K)"，本 axiom 显式统一二者，使两条证明路线可互相拼接。 升级路径：单一定义替代两个 axiom。 |
| `BSD/GrHChain389.lean:165` | `hyp389` | hyp389 : GrHChainHyp389 | *唯一假设实例**：本模块仅此一条 `axiom`（九降一的"一"）。 其可满足性由 `anchor_consistent_389` 给出显式实数见证，故不产生 `False`。 若日后接上 `ShaPOrder` 的定义体（L2），本实例的 `sha_square`/`sha_pos` 两字段可改为结构引理，实例降为七字段。 |
| `BSD/LSeries389.lean:56` | `Lambda_E389` | Lambda_E389 (s : ℝ) : ℝ | Dokchitser 型反射公式（N = 389，ε = +1，b_n = 2πn/√389）： Λ(s) = Σ_{n≥1} a_n(389a1) · [b_n^(s−2)·Γ(2−s, b_n) + b_n^(−s)·Γ(s, b_n)]。 待证明：椭圆曲线 L 函数的解析延拓与函数方程（mathlib 无自守 L 理论）。 这是**唯一**的解析黑盒；它由下面的 `L_E389_series_split` 在 s = 1 处钉住。 |
| `BSD/LSeries389.lean:71` | `L_E389_series_split` | L_E389_series_split (N : ℕ) : L_E389 1 = 2 * (∑ n ∈ Finset.range N, fE389 n) + 2 * ∑' n : ℕ, fE389 (n + N) | *钉住 `L_E389` 的等式**：Dokchitser 反射公式 s = 1 的 N-截断形式。 与 37a1 的 `L_E5_series_split` 完全同构。数学内容：ε = +1 时 s = 1 处 Λ(1) 的反射级数可以折成"正向 N 项 + 折叠尾"，乘以归一化因子后即得此式。 待证明：反射公式在 s = 1 的展开 + Γ(1) = 1（mathlib 已有）——归入分析债。 |
| `BSD/LSeries389Deriv.lean:584` | `LDoublePrime389_double_split` | LDoublePrime389_double_split (N : ℕ) : LDoublePrime389 1 = | *展开式**（第 2 步的解析等式）：反射公式对 s 微分两次、在 s = 1 取值、按 N 截断。 这是 `L_E5_series_split` 的二阶版本，同一类债（解析延拓 + 函数方程 + 微分）， 不是数值。数值侧已核：两边独立算到 3.9×10⁻¹³（`verify_double_split.py`）。 |
| `BSD/LSeries389Deriv.lean:616` | `midE389_800` | midE389_800 : (1.5 : ℝ) ≤ cGamma389 * L_E389 1 + 2 * (∑ n ∈ Finset.range 800, gE389 n) | N = 800 的有限和 ≥ 1.5。实算值 1.5186330005768535（`verify_double_split.py`，dps = 40； 与 Sage/Dokchitser 的 1.51863300057685 一致到 15 位）。取 1.5 留 1% 余量。 |
| `BSD/LSeries5.lean:68` | `ap_E` | ap_E (p : ℕ) : ℤ | E = 37a1 在好素 p 的 Hecke 系数 a_p(E) = p + 1 − #E(𝔽_p)（点计数）。 数值（文档 5.1 与 _tmp_nm3/a4_out.txt）：a₂ = −2, a₃ = −3, a₅ = −2, a₇ = −1, a₁₁ = −5, a₁₃ = −2, a₁₉ = 0, a₂₉ = 6, a₃₁ = −4, a₄₁ = −9, a₄₉ = −13, a₅₉ = 8。 待证明：模性 / 有限域点计数（ |
| `BSD/LSeries5.lean:71` | `ap_E_values` | ap_E_values : ap_E 2 = -2 ∧ ap_E 3 = -3 ∧ ap_E 5 = -2 ∧ ap_E 7 = -1 ∧ ap_E 11 = -5 ∧ ap_E 13 = -2 ∧ | a_p(E) 抽样值表（LMFDB / Cremona；文档 5.1）。 |
| `BSD/LSeries5.lean:103` | `ramanujan_ap_E` | ramanujan_ap_E (p : ℕ) : \|ap_E p\| ≤ 2 * Real.sqrt (p : ℝ) | Ramanujan 界：\|a_p(E)\| ≤ 2√p（Weil 猜想 d = 1 / Deligne；无条件）。 待证明：有限域点计数 + Hasse 界。 |
| `BSD/LSeries5.lean:111` | `ap5_satake` | ap5_satake (p : ℕ) (hp : Nat.Prime p) : ∃ α β : ℂ, (α + β : ℂ) = (ap5 p : ℂ) ∧ α * β = (p : ℂ) ∧ | Deligne（Weil 猜想 d = 1，无条件）：对素 p，E⁵ 的 Satake 参数 α_p, β_p 存在， α_p + β_p = a_p(E⁵)，α_p·β_p = p，‖α_p‖ = ‖β_p‖ = √p。 待证明：模性 / 有限域点计数（mathlib 无椭圆曲线理论）；与 ramanujan_ap_E 同级永久 axiom 风险。 注：由 ‖α‖ = ‖β‖ = √p 可推出 \|a_p\| ≤ 2√p（三角不等式），素 |
| `BSD/LSeries5.lean:375` | `GammaUpper` | GammaUpper (s b : ℝ) : ℝ | 不完全 Gamma Γ(s, b) = ∫_b^∞ t^(s−1) e^(−t) dt（mathlib 尚无；Dokchitser 反射公式输入）。 待证明：不完全 Gamma 的分析理论（可加积分定义）。 |
| `BSD/LSeries5.lean:380` | `Lambda_E5` | Lambda_E5 (s : ℝ) : ℝ | Dokchitser 型反射公式（N = 925，ε = +1，b_n = 2πn/√925）： Λ(s) = Σ_{n≥1} a_n(E⁵) · [b_n^(s−2)·Γ(2−s, b_n) + b_n^(−s)·Γ(s, b_n)]。 待证明：椭圆曲线 L 函数的解析延拓与函数方程（mathlib 无自守 L 理论）。 |
| `BSD/LSeries5.lean:642` | `L_E5_series_split` | L_E5_series_split (N : ℕ) : L_E5 1 = 2 * (∑ n ∈ Finset.range N, fE5 n) + 2 * ∑' n : ℕ, fE5 (n + N) | 数学 axiom（①c 的分层：等式为 axiom，界/收敛已升级为定理）： · `L_E5_series_split`：Dokchitser 反射公式 s = 1 的 N-截断等式（替代原 `L_E5_one_ne_zero` 判定黑盒）； · `coefficient_bound_aE5`（theorem）：\|a_n(E⁵)\| ≤ 2n——aE5 为有限值表（0..800，wrapper 定义 `aE5 n = if n ≤ 800 |
| `BSD/LSeries5_43.lean:62` | `ramanujan_ap_E_43` | ramanujan_ap_E_43 (p : ℕ) : \|ap_E_43 p\| ≤ 2 * Real.sqrt (p : ℝ) | Ramanujan 界：\|a_p(E)\| ≤ 2√p（Weil 猜想 d = 1 / Deligne，无条件）。 待证明：有限域点计数 + Hasse 界（mathlib 无椭圆曲线理论）。 |
| `BSD/LSeries5_43.lean:250` | `Lambda_E5_43` | Lambda_E5_43 (s : ℝ) : ℝ | — |
| `BSD/LSeries5_43.lean:256` | `L_E5_series_split_43` | L_E5_series_split_43 (N : ℕ) : L_E5_43 1 = 2 * (∑ n ∈ Finset.range N, fE5_43 n) + 2 * ∑' n : ℕ, fE5_43 (n + N) | Dokchitser 反射公式 s = 1 的 N-截断等式（axiom，设计口径同 37 版）。 |
| `BSD/LeibnizReduction.lean:203` | `L_fun_structure` | L_fun_structure : ∃ (L_E_fun : ℝ → ℝ) (L_EK_fun : ℝ → ℝ), L_EK_fun = (fun s => L_E_fun s * BSD.LSeries5.L_E5 s) ∧ | P* 对象的函数层结构（挂账 axiom，实现缺口）： 存在 C² 函数 L_E_fun（E/ℚ 的 L 函数）、L_EK_fun（E/K 的 L 函数）， L_EK_fun = L_E_fun · L_E5（Artin 分解恒等式，Main.lean 注释的"待证明"项）， 且 Positivity 的全部数值对象（中心值、一阶导、二阶导）都是这些函数在 s = 1 的对应值/导数值。 数学依据：模性（Wiles）+ 解析延拓 ⟹ 自 |
| `BSD/Main.lean:94` | `analyticRank` | analyticRank (E : Type) (K : Type) : ℕ | 解析秩：L(E,s) 在 s = 1 的零点阶（文档 4.3 口径）。 待证明：自守 L 函数完整理论（mathlib LSeries 尚未覆盖椭圆曲线）。 |
| `BSD/Main.lean:199` | `analytic_rank_K_eq_one_of_LK_prime_ne_zero` | analytic_rank_K_eq_one_of_LK_prime_ne_zero : LK_prime ≠ 0 → analyticRank Curve37a1 KFive = 1 | — |
| `BSD/Main.lean:224` | `InfinitePointWitness` | InfinitePointWitness (E : Type) (K : Type) : Prop | 无限阶点见证（数据锚点型命题，与 389a1 的 `PointsIndependent389` 同层）。 |
| `BSD/Main.lean:229` | `rank_ge_one_of_infinite_point` | rank_ge_one_of_infinite_point (E : Type) (K : Type) : InfinitePointWitness E K → 1 ≤ EulerSystem.Rank E K | Mordell–Weil 结构事实（定理级挂账）：存在无限阶点 ⟹ rank ≥ 1。 依据：E(K) 有限生成 ⟹ E(K) ≅ ℤ^r ⊕ (tors)，无限阶点迫使 r ≥ 1。 与 389a1 的 `rank_ge_two_of_points` 同类，本处给 rank +1 的版本。 |
| `BSD/Main.lean:242` | `has_infinite_point_37a1` | has_infinite_point_37a1 : InfinitePointWitness Curve37a1 ℚ | *37a1 的无限阶点锚点**：E(ℚ) ∋ P₀ = (0,0)，P₀ ≠ O 且无限阶。 证据链（第 1–2 步已是 `BSD.Count37a1` 的定理，不再外部数值）： 1. `BSD.Count37a1.nPoints_two : #E(𝔽₂) = 5`、`nPoints_three : #E(𝔽₃) = 7` （`native_decide` 枚举；Python 独立复核同值，a₂ = −2、a₃ = −3 与 `ap_E |
| `BSD/Main.lean:273` | `sel2_order_two_37a1` | sel2_order_two_37a1 : Sha11_389.SelPOrder Curve37a1 2 = 2 | *数据锚点：\|Sel₂(37a1)\| = 2**（2-下降 Selmer 群的阶）。 依据：E(ℚ) ≅ ℤ（LMFDB 37.a1，生成元 (0,0)；`rank_E_Q_eq_one` 已给出秩 1 的组织形态） ⟹ \|E(ℚ)/2E(ℚ)\| = 2（无 2-扭，`E(ℚ)[2] = {O}`）；Ш(37a1)[2] = 0（Ш 对 37a1 平凡， 文献与数值一致）⟹ 正合列 `0 → E(ℚ)/2E(ℚ) → Sel₂ → Ш[ |
| `BSD/Main.lean:305` | `rank_E5_Q_eq_zero_of_L_E5_ne_zero` | rank_E5_Q_eq_zero_of_L_E5_ne_zero : LSeries5.L_E5 1 ≠ 0 → mwRank Twist5 ℚ = 0 | rank E⁵(ℚ) = 0（文档 5.4(iv)，确定性判定）。 纯文献断言：Kolyvagin 的 Euler 系统定理 [Kolyvagin 1989]——E 是模椭圆曲线且 L(E,1) ≠ 0 ⟹ rank E(ℚ) = 0（且 Ш(E,ℚ) 有限）。 适用范围核验：E⁵ = 37a1 的 5-扭（N = 925 = 5²·37，ε = +1）由 BCDT 2001 全模性保证模性（无需半稳定；Kolyvagin 定理对模曲线 |
| `BSD/Main.lean:317` | `twist_decomposition` | twist_decomposition : mwRank Curve37a1 KFive = mwRank Curve37a1 ℚ + mwRank Twist5 ℚ | 二次扭分解：rank E(K) = rank E(ℚ) + rank E⁵(ℚ)，K = ℚ(√5)（文档 2.1）。 证明（纸面）：E(K) 是有限生成 ℤ[Gal(K/ℚ)]-模，σ 生成 Gal ⟹ 特征空间分解 E(K) ⊗ ℚ ≅ E(ℚ) ⊗ ℚ ⊕ E⁵(ℚ) ⊗ ℚ（Silverman [8]）。 待证明：Mordell–Weil 群的 Galois 模结构（特征空间分解）。 |
| `BSD/PStarOr/PStarOr.lean:61` | `formula_holds` | formula_holds : Prop | Flag: the refined BSD formula family (Channel A) holds. Carries no content here; the content lives in the Channel-A axiom layer. |
| `BSD/PStarOr/PStarOr.lean:66` | `uncond_holds` | uncond_holds : Prop | Flag: the unconditional analytic structure family (Channel B) holds. Carries no content here; the content lives in the Channel-B axiom layer (theorem-level axioms only; GRH retired). |
| `BSD/PStarOr/PStarOr.lean:69` | `formula_or_uncond` | formula_or_uncond : formula_holds ∨ uncond_holds | Immunity statement: P* needs only one of the two families. |
| `BSD/Positivity/Positivity.lean:150` | `LE_one` | LE_one : Real | Center value L(E,1) of E/Q. |
| `BSD/Positivity/Positivity.lean:153` | `LE5_one` | LE5_one : Real | Center value L(E^5,1) of the 5-twist. |
| `BSD/Positivity/Positivity.lean:156` | `LEK_one` | LEK_one : Real | Center value L(E/K,1). |
| `BSD/Positivity/Positivity.lean:159` | `Lprime_E_one` | Lprime_E_one : Real | First derivative at the center, L'(E,1). |
| `BSD/Positivity/Positivity.lean:162` | `Lprime_E5_one` | Lprime_E5_one : Real | First derivative at the center, L'(E^5,1). |
| `BSD/Positivity/Positivity.lean:165` | `Lprimeprime_E_one` | Lprimeprime_E_one : Real | Second derivative at the center, L''(E,1). |
| `BSD/Positivity/Positivity.lean:168` | `Lprimeprime_E5_one` | Lprimeprime_E5_one : Real | Second derivative at the center, L''(E^5,1). |
| `BSD/Positivity/Positivity.lean:171` | `Lprimeprime_EK_one` | Lprimeprime_EK_one : Real | Second derivative at the center, L''(E/K,1) — the P* object. |
| `BSD/Positivity/Positivity.lean:174` | `zeroOrderE` | zeroOrderE : Nat | ord_1 L(E, s): order of vanishing at s = 1. |
| `BSD/Positivity/Positivity.lean:177` | `zeroOrderE5` | zeroOrderE5 : Nat | ord_1 L(E^5, s). |
| `BSD/Positivity/Positivity.lean:180` | `analyticZeroOrder` | analyticZeroOrder : Nat | ord_1 L(E/K, s) — the analytic rank of E over K. |
| `BSD/Positivity/Positivity.lean:184` | `zeroOrder_additivity` | zeroOrder_additivity : analyticZeroOrder = zeroOrderE + zeroOrderE5 | Artin decomposition over K = Q(sqrt 5): ord_1 L(E/K) = ord_1 L(E) + ord_1 L(E^5). |
| `BSD/Positivity/Positivity.lean:190` | `leibniz_artin` | leibniz_artin : Lprimeprime_EK_one = | Leibniz rule on the Artin decomposition: L''(E/K,1) = L''(E,1)·L(E^5,1) + 2·L'(E,1)·L'(E^5,1) + L(E,1)·L''(E^5,1). (L(E/K) = L(E)·L(E^5) on the analytic side; second derivative of a product.) |
| `BSD/Positivity/Positivity.lean:196` | `L_value_zero_of_rank_pos` | L_value_zero_of_rank_pos : 1 <= zeroOrderE -> LE_one = 0 | Taylor structure: ord >= 1 forces the center value to vanish. |
| `BSD/Positivity/Positivity.lean:199` | `L_value_zero_of_rank_pos5` | L_value_zero_of_rank_pos5 : 1 <= zeroOrderE5 -> LE5_one = 0 | Taylor structure on the twist: ord >= 1 forces L(E^5,1) = 0. |
| `BSD/Positivity/Positivity.lean:203` | `Lprime_zero_of_rank_ne_one` | Lprime_zero_of_rank_ne_one : zeroOrderE != 1 -> Lprime_E_one = 0 | Taylor structure: ord != 1 forces the first derivative to vanish (a nonzero L'(1) is exactly what rank 1 means). |
| `BSD/Positivity/Positivity.lean:206` | `Lprime_zero_of_rank_ne_one5` | Lprime_zero_of_rank_ne_one5 : zeroOrderE5 != 1 -> Lprime_E5_one = 0 | Taylor structure on the twist, first derivative. |
| `BSD/Positivity/Positivity.lean:209` | `Lprimeprime_zero_of_rank_ne_two` | Lprimeprime_zero_of_rank_ne_two : zeroOrderE != 2 -> Lprimeprime_E_one = 0 | Taylor structure: ord != 2 forces the second derivative to vanish. |
| `BSD/Positivity/Positivity.lean:212` | `Lprimeprime_zero_of_rank_ne_two5` | Lprimeprime_zero_of_rank_ne_two5 : zeroOrderE5 != 2 -> Lprimeprime_E5_one = 0 | Taylor structure on the twist, second derivative. |
| `BSD/Positivity/Positivity.lean:223` | `Lprimeprime_ne_zero_of_rank_eq_two` | Lprimeprime_ne_zero_of_rank_eq_two : zeroOrderE = 2 -> Lprimeprime_E_one != 0 | Taylor structure, CONVERSE at rank 2 (definitional analytic fact): ord = 2 means the (s-1)^2 Taylor coefficient is nonzero, i.e. L''(1) != 0 — NO Kolyvagin input needed (unlike rank 1, where L'(1) != 0 is the deep Kolyva |
| `BSD/Positivity/Positivity.lean:226` | `Lprimeprime_ne_zero_of_rank_eq_two5` | Lprimeprime_ne_zero_of_rank_eq_two5 : zeroOrderE5 = 2 -> Lprimeprime_E5_one != 0 | Taylor structure, converse at rank 2, twist side (definitional). |
| `BSD/Positivity/Positivity.lean:231` | `l_one_pos_of_rank_zero` | l_one_pos_of_rank_zero : zeroOrderE = 0 -> 0 < LE_one | BSD positivity, rank 0 (THEOREM-level: Kolyvagin–Logachev & BSD rank-0 regime; the center value of a rank-0 curve is strictly positive, since the leading coefficient is Omega·Sha/\|T\|^2 > 0). |
| `BSD/Positivity/Positivity.lean:234` | `l_one_pos_of_rank_zero5` | l_one_pos_of_rank_zero5 : zeroOrderE5 = 0 -> 0 < LE5_one | BSD positivity, rank 0, twist side. |
| `BSD/Positivity/Positivity.lean:241` | `lprime_ne_zero_of_rank_one` | lprime_ne_zero_of_rank_one : zeroOrderE = 1 -> Lprime_E_one != 0 | Kolyvagin–Gross–Zagier: analytic rank exactly 1 forces the center derivative to be NONZERO (THEOREM-level: for rank 1 the weak BSD rank part is proved — ord_1 L(E) = 1 implies L'(1) != 0, Sha finite). This is the "Kolyva |
| `BSD/Positivity/Positivity.lean:244` | `lprime_ne_zero_of_rank_one5` | lprime_ne_zero_of_rank_one5 : zeroOrderE5 = 1 -> Lprime_E5_one != 0 | Kolyvagin–Gross–Zagier, twist side. |
| `BSD/Positivity/Positivity.lean:247` | `OmegaE` | OmegaE : Real | Real period of E (positive, THEOREM-level). |
| `BSD/Positivity/Positivity.lean:251` | `RegulatorE` | RegulatorE : Real | Neron–Tate regulator of E at rank 1 (positive for a generator of infinite order, THEOREM-level — height is positive definite). |
| `BSD/Positivity/Positivity.lean:255` | `ShaE` | ShaE : Real | Order of the Tate–Shafarevich group of E (a positive rational, if finite; finiteness is the conjecture — see bsd_formula_rank_one). |
| `BSD/Positivity/Positivity.lean:258` | `TorsionSizeE` | TorsionSizeE : Nat | Size of the torsion subgroup \|E(Q)_tors\| (positive integer). |
| `BSD/Positivity/Positivity.lean:261` | `OmegaE_pos` | OmegaE_pos : 0 < OmegaE | Real period positivity (THEOREM-level). |
| `BSD/Positivity/Positivity.lean:264` | `RegulatorE_pos` | RegulatorE_pos : 0 < RegulatorE | Regulator positivity (THEOREM-level: height positive-definiteness). |
| `BSD/Positivity/Positivity.lean:267` | `ShaE_pos` | ShaE_pos : 0 < ShaE | Sha is a positive rational number (trivial if finite). |
| `BSD/Positivity/Positivity.lean:270` | `TorsionSizeE_pos` | TorsionSizeE_pos : 0 < TorsionSizeE | Torsion size is positive (trivial). |
| `BSD/Positivity/Positivity.lean:280` | `bsd_formula_rank_one` | bsd_formula_rank_one : zeroOrderE = 1 -> | Rank-1 refined BSD formula (CONJECTURE-level, the SINGLE remaining positivity obstacle): L'(E,1) = Omega·R·Sha/\|T\|^2. The sign of L'(1) is therefore NOT an independent sign conjecture: every factor of the right-hand side |
| `BSD/Positivity/Positivity.lean:337` | `OmegaE5` | OmegaE5 : Real | Real period of E^5 (positive, THEOREM-level). |
| `BSD/Positivity/Positivity.lean:340` | `RegulatorE5` | RegulatorE5 : Real | Neron–Tate regulator of E^5 at rank 1 (positive, THEOREM-level). |
| `BSD/Positivity/Positivity.lean:343` | `ShaE5` | ShaE5 : Real | Order of the Tate–Shafarevich group of E^5 (positive rational). |
| `BSD/Positivity/Positivity.lean:346` | `TorsionSizeE5` | TorsionSizeE5 : Nat | Size of the torsion subgroup \|E^5(Q)_tors\| (positive integer). |
| `BSD/Positivity/Positivity.lean:349` | `OmegaE5_pos` | OmegaE5_pos : 0 < OmegaE5 | Real period positivity of E^5 (THEOREM-level). |
| `BSD/Positivity/Positivity.lean:352` | `RegulatorE5_pos` | RegulatorE5_pos : 0 < RegulatorE5 | Rank-1 regulator positivity of E^5 (THEOREM-level). |
| `BSD/Positivity/Positivity.lean:355` | `ShaE5_pos` | ShaE5_pos : 0 < ShaE5 | Sha of E^5 is a positive rational (trivial if finite). |
| `BSD/Positivity/Positivity.lean:358` | `TorsionSizeE5_pos` | TorsionSizeE5_pos : 0 < TorsionSizeE5 | Torsion size of E^5 is positive (trivial). |
| `BSD/Positivity/Positivity.lean:363` | `bsd_formula_rank_one5` | bsd_formula_rank_one5 : zeroOrderE5 = 1 -> | Rank-1 refined BSD formula for E^5 (CONJECTURE-level, the SINGLE remaining positivity obstacle on the twist side): the symmetric decomposition of `bsd_formula_rank_one`. |
| `BSD/Positivity/Positivity.lean:382` | `Regulator2E` | Regulator2E : Real | Rank-2 regulator of E: the 2x2 Neron–Tate height-matrix determinant (positive, THEOREM-level — the height pairing is positive definite, so the Gram determinant of two linearly independent generators is strictly positive) |
| `BSD/Positivity/Positivity.lean:386` | `Regulator2E_pos` | Regulator2E_pos : 0 < Regulator2E | Rank-2 regulator positivity (THEOREM-level: positive-definite 2x2 Gram determinant). |
| `BSD/Positivity/Positivity.lean:397` | `bsd_formula_rank_two` | bsd_formula_rank_two : zeroOrderE = 2 -> | Rank-2 refined BSD formula (CONJECTURE-level, the SINGLE remaining positivity obstacle at rank 2): L''(E,1) = 2·Omega·R2·Sha/\|T\|^2 (leading coefficient L''(1)/2 = Omega·R2·Sha/\|T\|^2; the 2 is the 1/2! = 1/2 from the Tayl |
| `BSD/Positivity/Positivity.lean:402` | `Regulator2E5` | Regulator2E5 : Real | Rank-2 regulator of E^5 (2x2 determinant, positive, THEOREM-level). |
| `BSD/Positivity/Positivity.lean:405` | `Regulator2E5_pos` | Regulator2E5_pos : 0 < Regulator2E5 | Rank-2 regulator positivity of E^5 (THEOREM-level). |
| `BSD/Positivity/Positivity.lean:408` | `bsd_formula_rank_two5` | bsd_formula_rank_two5 : zeroOrderE5 = 2 -> | Rank-2 refined BSD formula for E^5 (CONJECTURE-level, symmetric). |
| `BSD/Positivity/Positivity.lean:447` | `LppEK_zero_of_rank_ge_three` | LppEK_zero_of_rank_ge_three : 3 <= analyticZeroOrder -> Lprimeprime_EK_one = 0 | Taylor cutoff: ord_1 L(E/K) >= 3 forces L''(E/K,1) = 0 — this is why P* must restrict its hypothesis to rank EXACTLY 2 (the original "positive lower bound for all rank >= 2" phrasing is false at rank 3 and above; the P*  |
| `BSD/Positivity/Positivity.lean:553` | `zeroOrder389E` | zeroOrder389E : Nat | ord_1 L(389a1, s). |
| `BSD/Positivity/Positivity.lean:556` | `zeroOrder389E5` | zeroOrder389E5 : Nat | ord_1 L(389a1^5, s). |
| `BSD/Positivity/Positivity.lean:562` | `zeroOrder389E_eq_two` | zeroOrder389E_eq_two : zeroOrder389E = 2 | 389a1/Q has analytic rank 2 — Cremona ecdata allbsd authoritative line: `389 a 1 [0,1,1,-2,0] 2 1 1 4.98042512171011 0.759316500288427 0.152460177943144 1` (rank column = 2; 0.759316500288427 = L''(1)/2). |
| `BSD/Positivity/Positivity.lean:567` | `zeroOrder389E5_eq_zero` | zeroOrder389E5_eq_zero : zeroOrder389E5 = 0 | 389a1's 5-twist has rank 0: L(E^5,1) = 8.909 != 0 (numeric probe, Q = 3000 convergent pipeline; eps(E^5) = eps(E)*chi_5(389) = +1, even rank allowed, measured 0). |
| `BSD/Positivity/Positivity.lean:576` | `Lprimeprime389E_one` | Lprimeprime389E_one : Real | L''(389a1,1) — the analytic second derivative of L(389a1, s) at s = 1 (value of the (2,0) branch's E-component). |
| `BSD/Positivity/Positivity.lean:597` | `probe389_strict_pos` | probe389_strict_pos : 0 < Lprimeprime389E_one | — |
| `BSD/Positivity/Positivity.lean:601` | `zeroOrder106E` | zeroOrder106E : Nat | ord_1 L(106b1, s) — a rank-1 curve with conductor N = 106 ≡ 1 (mod 5) (eps(E^5) = eps(E)*chi_5(106) = (−1)(+1) = −1: odd rank allowed). |
| `BSD/Positivity/Positivity.lean:604` | `zeroOrder106E5` | zeroOrder106E5 : Nat | ord_1 L(106b1^5, s). |
| `BSD/Positivity/Positivity.lean:607` | `zeroOrder106E_eq_one` | zeroOrder106E_eq_one : zeroOrder106E = 1 | 106b1/Q has analytic rank 1 (Cremona allbsd rank column). |
| `BSD/Positivity/Positivity.lean:611` | `zeroOrder106E5_eq_one` | zeroOrder106E5_eq_one : zeroOrder106E5 = 1 | 106b1's 5-twist has rank 1: L(E^5,1) < 1e-6 (zero) and L'(E^5,1) = 4.2345 != 0 (numeric probe, Q = 3000). |
| `BSD/Positivity/Positivity.lean:634` | `Lprime106E_one` | Lprime106E_one : Real | First derivative of L(106b1, s) at the center. |
| `BSD/Positivity/Positivity.lean:637` | `Lprime106E5_one` | Lprime106E5_one : Real | First derivative of L(106b1^5, s) at the center. |
| `BSD/Positivity/Positivity.lean:657` | `entanglement_pos_106` | entanglement_pos_106 : 0 < Lprime106E_one * Lprime106E5_one | — |
| `BSD/Positivity/Positivity.lean:660` | `Lprime79E_one` | Lprime79E_one : Real | First derivative of L(79a1, s) at the center. |
| `BSD/Positivity/Positivity.lean:663` | `Lprime79E5_one` | Lprime79E5_one : Real | First derivative of L(79a1^5, s) at the center. |
| `BSD/Positivity/Positivity.lean:667` | `entanglement_pos_79a1` | entanglement_pos_79a1 : 0 < Lprime79E_one * Lprime79E5_one | Strict interval verification (79a1): product in [2.37398827988610339, 2.37398909782306866], lo > 0. |
| `BSD/Positivity/Positivity.lean:670` | `Lprime89E_one` | Lprime89E_one : Real | First derivative of L(89a1, s) at the center. |
| `BSD/Positivity/Positivity.lean:673` | `Lprime89E5_one` | Lprime89E5_one : Real | First derivative of L(89a1^5, s) at the center. |
| `BSD/Positivity/Positivity.lean:677` | `entanglement_pos_89a1` | entanglement_pos_89a1 : 0 < Lprime89E_one * Lprime89E5_one | Strict interval verification (89a1): product in [2.74855253228599805, 2.74855350821509647], lo > 0. |
| `BSD/Positivity/Positivity.lean:680` | `Lprime91E_one` | Lprime91E_one : Real | First derivative of L(91a1, s) at the center. |
| `BSD/Positivity/Positivity.lean:683` | `Lprime91E5_one` | Lprime91E5_one : Real | First derivative of L(91a1^5, s) at the center. |
| `BSD/Positivity/Positivity.lean:687` | `entanglement_pos_91a1` | entanglement_pos_91a1 : 0 < Lprime91E_one * Lprime91E5_one | Strict interval verification (91a1): product in [3.05101590912779219, 3.05101703276215197], lo > 0. |
| `BSD/Positivity/Positivity.lean:690` | `Lprime99E_one` | Lprime99E_one : Real | First derivative of L(99a1, s) at the center. |
| `BSD/Positivity/Positivity.lean:693` | `Lprime99E5_one` | Lprime99E5_one : Real | First derivative of L(99a1^5, s) at the center. |
| `BSD/Positivity/Positivity.lean:697` | `entanglement_pos_99a1` | entanglement_pos_99a1 : 0 < Lprime99E_one * Lprime99E5_one | Strict interval verification (99a1): product in [2.60777345684348205, 2.60777443631160377], lo > 0. |
| `BSD/Positivity/Positivity.lean:700` | `Lprime101E_one` | Lprime101E_one : Real | First derivative of L(101a1, s) at the center. |
| `BSD/Positivity/Positivity.lean:703` | `Lprime101E5_one` | Lprime101E5_one : Real | First derivative of L(101a1^5, s) at the center. |
| `BSD/Positivity/Positivity.lean:707` | `entanglement_pos_101a1` | entanglement_pos_101a1 : 0 < Lprime101E_one * Lprime101E5_one | Strict interval verification (101a1): product in [2.83147604482945692, 2.83147705700724694], lo > 0. |
| `BSD/PositivityGRH/PositivityGRH.lean:90` | `L_E` | L_E : ℝ → ℝ | L(E, s) as a real function on the axis (extends the center-value objects of BSD.Positivity). |
| `BSD/PositivityGRH/PositivityGRH.lean:93` | `continuous_L_E` | continuous_L_E : ContinuousOn L_E (Set.Icc (1 : ℝ) (3 / 2 : ℝ)) | Continuity on [1, 3/2] (analyticity of L). |
| `BSD/PositivityGRH/PositivityGRH.lean:97` | `L_E_pos_ge_three_halves` | L_E_pos_ge_three_halves : ∀ s : ℝ, (3 / 2 : ℝ) ≤ s → 0 < L_E s | Euler-product positivity, s >= 3/2 (including endpoint by continuity + zero-freeness of the Euler product on (3/2, ∞)). |
| `BSD/PositivityGRH/PositivityGRH.lean:106` | `zero_free_re_one_side` | zero_free_re_one_side : ∀ s : ℝ, (1 : ℝ) < s → s < (3 / 2 : ℝ) → L_E s ≠ 0 | Zero-free region Re(s) > 1 restricted to (1, 3/2): L(E, s) has no zeros there. UNCONDITIONAL THEOREM for a GL2 cuspidal self-dual L-function (modular E over Q(sqrt 5)): in Re(s) > 1 the Euler product converges absolutely |
| `BSD/PositivityGRH/PositivityGRH.lean:109` | `taylor_first_L_E` | taylor_first_L_E : Tendsto (fun δ : ℝ => L_E (1 + δ) / δ) (𝓝[>] (0 : ℝ)) (𝓝 Lprime_E_one) | Taylor quotient, rank-1 center: L(1+δ)/δ → L'(1) as δ → 0+. |
| `BSD/PositivityGRH/PositivityGRH.lean:113` | `taylor_second_L_E` | taylor_second_L_E : Tendsto (fun δ : ℝ => L_E (1 + δ) / δ ^ 2) (𝓝[>] (0 : ℝ)) (𝓝 (Lprimeprime_E_one / 2)) | Taylor quotient, rank-2 center: L(1+δ)/δ² → L''(1)/2 as δ → 0+. |
| `BSD/PositivityGRH/PositivityGRH.lean:117` | `L_E5` | L_E5 : ℝ → ℝ | L(E^5, s) as a real function. |
| `BSD/PositivityGRH/PositivityGRH.lean:120` | `continuous_L_E5` | continuous_L_E5 : ContinuousOn L_E5 (Set.Icc (1 : ℝ) (3 / 2 : ℝ)) | Continuity on [1, 3/2]. |
| `BSD/PositivityGRH/PositivityGRH.lean:123` | `L_E5_pos_ge_three_halves` | L_E5_pos_ge_three_halves : ∀ s : ℝ, (3 / 2 : ℝ) ≤ s → 0 < L_E5 s | Euler-product positivity, s >= 3/2. |
| `BSD/PositivityGRH/PositivityGRH.lean:127` | `zero_free_re_one_side5` | zero_free_re_one_side5 : ∀ s : ℝ, (1 : ℝ) < s → s < (3 / 2 : ℝ) → L_E5 s ≠ 0 | Zero-free region Re(s) > 1 for the twist (unconditional theorem, same argument). |
| `BSD/PositivityGRH/PositivityGRH.lean:130` | `taylor_first_L_E5` | taylor_first_L_E5 : Tendsto (fun δ : ℝ => L_E5 (1 + δ) / δ) (𝓝[>] (0 : ℝ)) (𝓝 Lprime_E5_one) | Taylor quotient, twist, rank-1 center. |
| `BSD/PositivityGRH/PositivityGRH.lean:134` | `taylor_second_L_E5` | taylor_second_L_E5 : Tendsto (fun δ : ℝ => L_E5 (1 + δ) / δ ^ 2) (𝓝[>] (0 : ℝ)) (𝓝 (Lprimeprime_E5_one / 2)) | Taylor quotient, twist, rank-2 center. |
| `BSD/PositivityGRH/PositivityGRH.lean:140` | `rootNumberE` | rootNumberE : ℝ | Root number of L(E, ·), the GL2 functional-equation sign (±1). |
| `BSD/PositivityGRH/PositivityGRH.lean:143` | `rootNumberE_eq_pos_or_neg` | rootNumberE_eq_pos_or_neg : rootNumberE = 1 ∨ rootNumberE = -1 | Root number is ±1. |
| `BSD/PositivityGRH/PositivityGRH.lean:150` | `L_E_fe` | L_E_fe (σ : ℝ) (h1 : (1 / 2 : ℝ) < σ) (h2 : σ < 1) : (0 < L_E σ ↔ 0 < rootNumberE * L_E (2 - σ)) ∧ (L_E σ = 0 ↔ L_E (2 - σ) = 0) | Functional equation, real-axis form on (1/2, 1): for real coefficients the gamma factors and N^{s/2} are positive on the real axis, so for σ ∈ (1/2, 1): sign L(σ) = ε · sign L(2−σ), and L(σ) = 0 ⟺ L(2−σ) = 0. (待证明：函数方程的  |
| `BSD/PositivityGRH/PositivityGRH.lean:154` | `rootNumberE5` | rootNumberE5 : ℝ | Root number of L(E^5, ·). |
| `BSD/PositivityGRH/PositivityGRH.lean:157` | `rootNumberE5_eq_pos_or_neg` | rootNumberE5_eq_pos_or_neg : rootNumberE5 = 1 ∨ rootNumberE5 = -1 | Root number is ±1. |
| `BSD/PositivityGRH/PositivityGRH.lean:160` | `L_E5_fe` | L_E5_fe (σ : ℝ) (h1 : (1 / 2 : ℝ) < σ) (h2 : σ < 1) : (0 < L_E5 σ ↔ 0 < rootNumberE5 * L_E5 (2 - σ)) ∧ (L_E5 σ = 0 ↔ L_E5 (2 - σ) = 0) | Functional equation, real-axis form for the twist. |
| `BSD/Probe389/Probe389.lean:87` | `rootNumberE389` | rootNumberE389 : Int | Global root number of E = 389a1/Q. |
| `BSD/Probe389/Probe389.lean:90` | `rootNumberE3895` | rootNumberE3895 : Int | Global root number of the quadratic twist E^5/Q (389a1's 5-twist). |
| `BSD/Probe389/Probe389.lean:93` | `rootNumberK389` | rootNumberK389 : Int | Global root number of E/K, K = Q(sqrt 5). |
| `BSD/Probe389/Probe389.lean:97` | `rootNumberE389_eq_one` | rootNumberE389_eq_one : rootNumberE389 = 1 | epsilon(E) = +1: L(E,s) has even functional-equation sign. (For 389a1, analytic rank 2 forces eps = +1; LMFDB/Sage.) |
| `BSD/Probe389/Probe389.lean:102` | `rootNumberE3895_eq_one` | rootNumberE3895_eq_one : rootNumberE3895 = 1 | epsilon(E^5) = +1: chi_5 primitive even, gcd(N_E,5) = gcd(389,5) = 1, so no local correction terms; epsilon(E^5) = epsilon(E)*chi_5(389) = (+1)*(+1) = +1. (chi_5(389): 389 mod 5 = 4, a square mod 5.) |
| `BSD/Probe389/Probe389.lean:105` | `rootNumberK389_eq_one` | rootNumberK389_eq_one : rootNumberK389 = 1 | epsilon(E/K) = +1: product rule epsilon(E/K) = epsilon(E)*epsilon(E^5). |
| `BSD/Probe389/Probe389.lean:108` | `zeroOrderE389` | zeroOrderE389 : Nat | ord_1 L(E, s), E = 389a1. |
| `BSD/Probe389/Probe389.lean:111` | `zeroOrderE3895` | zeroOrderE3895 : Nat | ord_1 L(E^5, s). |
| `BSD/Probe389/Probe389.lean:114` | `analyticZeroOrder389` | analyticZeroOrder389 : Nat | ord_1 L(E/K, s) — the analytic side of the rank of E/K. |
| `BSD/Probe389/Probe389.lean:117` | `parity_neg_one` | parity_neg_one : forall {eps : Int} {r : Nat}, eps = -1 -> exists k : Nat, r = 2 * k + 1 | Functional-equation parity: eps = -1 forces odd order. |
| `BSD/Probe389/Probe389.lean:120` | `parity_pos_one` | parity_pos_one : forall {eps : Int} {r : Nat}, eps = 1 -> exists k : Nat, r = 2 * k | Functional-equation parity: eps = +1 forces even order. |
| `BSD/Probe389/Probe389.lean:124` | `zeroOrder_additivity389` | zeroOrder_additivity389 : analyticZeroOrder389 = zeroOrderE389 + zeroOrderE3895 | Artin decomposition over K = Q(sqrt 5): ord_1 L(E/K) = ord_1 L(E) + ord_1 L(E^5). |
| `BSD/Probe389/Probe389.lean:130` | `analyticRankE389_eq_two` | analyticRankE389_eq_two : analyticZeroOrder389 = 2 | THE PROBE DATA POINT: the analytic rank of 389a1/K is 2. Established externally: analytic_rank(E/Q) = 2 (five Sage algorithms, LMFDB), and 2 is the minimal conductor with rank 2 (389). Independent numeric support: L''(1) |
| `BSD/Probe389/Probe389.lean:273` | `KolyvaginBound389` | KolyvaginBound389 : Nat × Nat | Placeholder bound type (pair of natural bounds). |
| `BSD/Probe389/Probe389.lean:281` | `kolyvaginBound389_eq_zero` | kolyvaginBound389_eq_zero : KolyvaginBound389 = (0, 0) | Kolyvagin bound for 389a1: (0,0) per Sage `E.sha().bound_kolyvagin()`. Meaning: the Kolyvagin Euler-system bound is void in rank 2 — the method has no rank-2 refinement. Kept as a placeholder axiom with the upgrade path: |
| `BSD/Probe5077/Probe5077.lean:108` | `rootNumberE5077` | rootNumberE5077 : Int | Global root number of E = 5077a1/Q. |
| `BSD/Probe5077/Probe5077.lean:111` | `rootNumberE50775` | rootNumberE50775 : Int | Global root number of the quadratic twist E^5/Q (5077a1's 5-twist). |
| `BSD/Probe5077/Probe5077.lean:115` | `rootNumberE5077_eq_neg_one` | rootNumberE5077_eq_neg_one : rootNumberE5077 = -1 | epsilon(E) = −1: L(E,s) has odd functional-equation sign. (For 5077a1, analytic rank 3 forces eps = −1; Cremona/BGZ.) |
| `BSD/Probe5077/Probe5077.lean:120` | `rootNumberE50775_eq_pos_one` | rootNumberE50775_eq_pos_one : rootNumberE50775 = 1 | epsilon(E^5) = +1: chi_5 primitive, gcd(N_E,5) = gcd(5077,5) = 1, so epsilon(E^5) = epsilon(E)*chi_5(5077) = (−1)*(−1) = +1. (chi_5(5077): 5077 mod 5 = 2, a NON-square mod 5.) |
| `BSD/Probe5077/Probe5077.lean:123` | `zeroOrderE5077` | zeroOrderE5077 : Nat | ord_1 L(E, s), E = 5077a1. |
| `BSD/Probe5077/Probe5077.lean:126` | `zeroOrderE50775` | zeroOrderE50775 : Nat | ord_1 L(E^5, s). |
| `BSD/Probe5077/Probe5077.lean:129` | `analyticZeroOrder5077` | analyticZeroOrder5077 : Nat | ord_1 L(E/K, s) — the analytic side of the rank of E/K. |
| `BSD/Probe5077/Probe5077.lean:132` | `parity_neg_one` | parity_neg_one : forall {eps : Int} {r : Nat}, eps = -1 -> exists k : Nat, r = 2 * k + 1 | Functional-equation parity: eps = -1 forces odd order. |
| `BSD/Probe5077/Probe5077.lean:135` | `parity_pos_one` | parity_pos_one : forall {eps : Int} {r : Nat}, eps = 1 -> exists k : Nat, r = 2 * k | Functional-equation parity: eps = +1 forces even order. |
| `BSD/Probe5077/Probe5077.lean:139` | `zeroOrder_additivity5077` | zeroOrder_additivity5077 : analyticZeroOrder5077 = zeroOrderE5077 + zeroOrderE50775 | Artin decomposition over K = Q(sqrt 5): ord_1 L(E/K) = ord_1 L(E) + ord_1 L(E^5). |
| `BSD/Probe5077/Probe5077.lean:145` | `analyticRankE5077_eq_three` | analyticRankE5077_eq_three : analyticZeroOrder5077 = 3 | THE PROBE DATA POINT: the analytic rank of 5077a1/K is 3. Established externally: BGZ classical rank-3 curve; Cremona Table 4 BSD data L'''(1)/6 = 1.73184990 != 0, and the independent numeric probe above reproduces it to |
| `BSD/Probe5077/Probe5077.lean:150` | `LTriplePrime5077` | LTriplePrime5077 : Real -> Real | Abstract L-series object for 5077a1 (placeholder; the real object would be the automorphic L-function attached to the newform of level 5077). |
| `BSD/Probe5077/Probe5077.lean:155` | `LTriplePrime5077_nonzero` | LTriplePrime5077_nonzero : LTriplePrime5077 1 != 0 | Numeric witness for the leading coefficient: L'''(5077a1,1) != 0. probe5077_numeric.py gives 1.7345 (h = 0.01); Cremona Table 4 gives 1.73184990. Upgrade path: Dokchitser algorithm in Lean. |
| `BSD/RankTwo389.lean:53` | `PointsIndependent389` | PointsIndependent389 : Prop | 389a1 的两个独立无限阶点（P₁ = (−1:1:1), P₂ = (0:−1:1)）。 独立性（det > 1/10 > 0 数值下界）与无限阶（N₅, N₇ 互素 ⟹ torsion 平凡） 的数值依据见 `points_independent_389` 的 docstring。 |
| `BSD/RankTwo389.lean:68` | `points_independent_389` | points_independent_389 : PointsIndependent389 | 数据挂账：P₁, P₂ 独立且无限阶（数值锚点细化，2026-10-16）： · 独立（B）：高度配对 det = 0.15246017794314375162... > 1/10 > 0 ——G3 数值下界量化：Sage regulator(precision=200) 的 2×2 高度配对矩阵 [[0.686667083305587, 0.268478098806726], [0.268478098806726, 0.3270007 |
| `BSD/RankTwo389.lean:72` | `rank_ge_two_of_points` | rank_ge_two_of_points : PointsIndependent389 → 2 ≤ Rank Curve389a1 K389a1 | Mordell–Weil 基本事实（定理级挂账）：两个独立无限阶点 ⟹ rank ≥ 2 （自由阿贝尔群的秩 ≥ 线性无关元的个数）。 |
| `BSD/SelmerDescent.lean:49` | `SelFiniteE` | SelFiniteE : Prop | Selmer p^∞ 有限性（ℚ 侧）。数学语义：Sel(E,ℚ,p^∞) 有限。 |
| `BSD/SelmerDescent.lean:52` | `SelFiniteE5` | SelFiniteE5 : Prop | Selmer p^∞ 有限性（E⁵ 侧）。 |
| `BSD/SelmerDescent.lean:55` | `SelFiniteEK` | SelFiniteEK : Prop | Selmer p^∞ 有限性（K 侧）。 |
| `BSD/SelmerDescent.lean:65` | `selmer_finite_EK_of_both` | selmer_finite_EK_of_both : SelFiniteE → SelFiniteE5 → SelFiniteEK | *二次 descent 正合列**（挂账 axiom，数学定理）： 0 → Sel(E,ℚ,p^∞) → Sel(E/K,p^∞) → Sel(E⁵,ℚ,p^∞) → 0 （坏 p 处有限修正；χ-不变子群 / χ-反不变商）。 推论（标准）：两端 Sel 有限 ⟹ 中间 Sel 有限。 数学依据：Gal(K/ℚ) 特征分解下的 Selmer 群长正合列——无条件定理； Lean 缺代数数论库（Selmer 群、descent 理论）， |
| `BSD/SelmerDescent.lean:74` | `sha_finite_of_selmer_finite` | sha_finite_of_selmer_finite : SelFiniteEK → BSD.SymmetryReduction.ShaFiniteEK | *descent 序列**（挂账 axiom，数学定理）： 0 → E(K)/p^n·E(K) → Selⁿ(E/K) → Sha(E/K)[p^n] → 0 逐 n 成立； 故 Selmer p^∞ 有限 ⟹ Sha(E/K) 有限。 数学依据：经典 descent 正合列 + 挠群结构（Kummer 理论）——无条件定理； Lean 缺代数数论库，挂账。 |
| `BSD/SelmerDescent.lean:80` | `sel_finite_E_of_rank_le_one` | sel_finite_E_of_rank_le_one : BSD.Positivity.zeroOrderE ≤ 1 → SelFiniteE | Kolyvagin（Selmer 形式，ℚ 侧）：解析秩 ≤ 1 ⟹ Sel(E/ℚ,p^∞) 有限。 欧拉系统控制 Selmer 群；模曲线类内已证。 |
| `BSD/SelmerDescent.lean:83` | `sel_finite_E5_of_rank_le_one` | sel_finite_E5_of_rank_le_one : BSD.Positivity.zeroOrderE5 ≤ 1 → SelFiniteE5 | Kolyvagin（Selmer 形式，E⁵ 侧）。 |
| `BSD/SelmerLayer.lean:31` | `SelDim` | SelDim (E : Type) (p : ℕ) : ℕ | dim_{ℚ_p} Sel(ℚ, V_pE)：p-adic Selmer 群的 ℚ_p-维数。 2026-12-01（C 收口）：补上 `p` 形参。原本不带 `p`，却出现在对所有 `p` 成立的 等式 `SelDim E = Rank E K + ShaCorank E p` 里，形式上等价于"corank 与 p 无关"， 真实对象上为假（不同 p 的 p-primary corank 本就不同）。 |
| `BSD/SelmerLayer.lean:34` | `ShaCorank` | ShaCorank (E : Type) (p : ℕ) : ℕ | corank_{ℤ_p} Ш[p^∞](E/ℚ)：Tate–Shafarevich p-primary 部分的 corank。 |
| `BSD/SelmerLayer.lean:41` | `ShaPOrder` | ShaPOrder (E : Type) (p : ℕ) : ℕ | #Ш[p](E/ℚ)：Tate–Shafarevich 群 p-torsion 部分的阶（有限时取数值；与 `ShaCorank` （p-primary corank）不同对象）。 |
| `BSD/SelmerLayer.lean:44` | `SelPOrder` | SelPOrder (E : Type) (p : ℕ) : ℕ | #Sel_p(E/ℚ)：p-Selmer 群（E(ℚ)[p] 上的全局 descent 对象）的阶。 |
| `BSD/SelmerLayer.lean:52` | `sel_dim_eq_rank_add_sha_corank` | sel_dim_eq_rank_add_sha_corank (E : Type) (p : ℕ) : SelDim E p = Rank E Rat + ShaCorank E p | descent 序列（ℚ 侧）：0 → E(ℚ)⊗ℚ_p → Sel(ℚ,V_pE) → T_p(Ш)⊗ℚ_p → 0 的维数形式。 2026-12-01（C 收口）：**去掉 `K` 形参，秩固定按 ℚ 计**。原式 `SelDim E = Rank E K + ShaCorank E p` 对**所有** `K` 成立，形式上等价于 "秩不随扩域增长"（`E: y² = x³ − x` 在 ℚ(i) 上秩从 0 升到 2），真实对象 |
| `BSD/SelmerLayer.lean:59` | `sha_p_descent_order` | sha_p_descent_order (E : Type) (p : ℕ) : ShaPOrder E p = SelPOrder E p / (p ^ Rank E Rat) | descent 正合列 0 → E(ℚ)/pE(ℚ) → Sel_p(E) → Ш[p] → 0 的阶形式： E[p](ℚ) = 0 时 E(ℚ)/pE(ℚ) ≅ (ℤ/p)^rank，故 #Ш[p] = #Sel_p / p^rank。 2026-12-01（C 收口）：去掉 `K` 形参。理由同上——右侧 `Rank E K` 随 `K` 变， 左侧 `ShaPOrder E p` 不变，`∀K` 形式为假。 |
| `BSD/SelmerLayer.lean:69` | `sel_p_order_eq_p_pow_dim` | sel_p_order_eq_p_pow_dim (E : Type) (p : ℕ) : ShaCorank E p = 0 → SelPOrder E p = p ^ SelDim E p | Selmer 群阶与维数的桥（结构 axiom，定理级）：Ш 的 p-部分 corank = 0 时， #Sel_p = p^{dim Sel(ℚ,V_pE)}。 依据：E[p](ℚ) = 0 且 corank_{ℤ_p} Ш = 0 时，Sel_p(E) 是 F_p-向量空间、 且 Sel(V_pE) = Sel_p(E) ⊗ ℚ_p，故 #Sel_p = p^dim（Silverman X §4 / Greenberg 控制定理的有 |
| `BSD/SelmerLayer.lean:78` | `ShaPOrder_pos` | ShaPOrder_pos (E : Type) (p : ℕ) : 0 < ShaPOrder E p | Ш[p] 至少含单位类：`#Ш[p] ≥ 1`。 2026-12-16：**新加，用来替换 `sel2_rank_bound` 那条 axiom**。理由见下方 `sel2_rank_bound` 的 docstring：上界本身是 `sha_p_descent_order` 的推论， 真正需要的外部输入只剩「Ш[p] 非空（0 在里面）」这一条，它比原来那条把 Kummer 像落进 Sel₂ 的全套局部条件都吞掉的 axiom 弱得多 |
| `BSD/Sha11_389.lean:63` | `Ordinary11_389` | Ordinary11_389 : OrdinaryAt Curve389a1 11 | 389a1 在 11 有 good ordinary 归约（a₁₁ = −4 ≠ 0 mod 11）。 |
| `BSD/Sha11_389.lean:66` | `ThetaOrderTwo389` | ThetaOrderTwo389 : Prop | ord_T Θ_{f/K} = 2：E/K 反cyclotomic p-adic L 函数在 T=0 二阶消失。 |
| `BSD/Sha11_389.lean:71` | `theta_order_two_389` | theta_order_two_389 : ThetaOrderTwo389 | ord_T Θ_{f/K} = 2（数值证据见下"Sage Brandt module 复刻"证据块）： Sage 复刻独立判定 T⁰ = T¹ = 0、T² ≢ 0 (mod 11)，与 CH22 Table 1 靶（ord_T = 2）一致； 709a1 交叉复现。逐系数对靶未达成（f_E 归一化细节，论文未给）——不影响 ord_T 判定（结构性质）。 |
| `BSD/Sha11_389.lean:74` | `KatoNonzero389` | KatoNonzero389 : Prop | 广义 Kato 类 κ_{α,α⁻¹}(f,g,g*) ∈ Sel(ℚ,V₁₁E) 非零。 |
| `BSD/Sha11_389.lean:137` | `L11OrderTwo389` | L11OrderTwo389 : Prop | L₁₁(T) 的 ord_T = 2：展开式 L₁₁(T) = c₂T² + c₃T³ + …（T=0 处二阶消失，c₂ ≢ 0 mod 11）。 |
| `BSD/Sha11_389.lean:140` | `l11_order_two_389` | l11_order_two_389 : L11OrderTwo389 | series(11) 数值验证挂账：L₁₁(T) ≡ 9T² + 9T³ + … mod 11（T⁰≡0 mod 11⁴, T¹≡0 mod 11, T²≠0 mod 11）。 |
| `BSD/Sha11_389.lean:165` | `LpOrder` | LpOrder (p : ℕ) : ℕ | 389a1 在 p 的 ordinary p-adic L 函数的消没阶 ord_T L_p（抽象为 ℕ，Iwasawa λ 相关）。 |
| `BSD/Sha11_389.lean:168` | `lp_order_two_all_389` | lp_order_two_all_389 : ∀ p ∈ ({3, 5, 7, 11, 13, 17, 19} : Finset ℕ), LpOrder p = 2 | L_p 全素数二阶消没（单 axiom）：∀ p ∈ {3,5,7,11,13,17,19}，ord_T L_p = 2。 |
| `BSD/Sha11_389.lean:195` | `LTwistNonzero389` | LTwistNonzero389 : Prop | L(E^K,1) ≠ 0：E^K = E^χ（389a1 的 ℚ(√−2)-twist，conductor 24896）的 Hasse–Weil L 值非零 （解析秩 0）。CH22 Theorem A 假设第 1 项。 数值证据：PARI ellanalyticrank 实测 rank(E^χ) = 0 且 L(E^χ,1) = 2.7884581989… ≠ 0（无条件）。 注：CH22 的 L(E^K,1) 指 E 的 K-二次扭 |
| `BSD/Sha11_389.lean:198` | `l_twist_nonzero_389` | l_twist_nonzero_389 : LTwistNonzero389 | L(E^χ,1) ≠ 0 的数值-解析证据挂账（ellanalyticrank：rank 0 + L 值非零）。 |
| `BSD/Sha11_389.lean:201` | `LambdaTwistZero389` | LambdaTwistZero389 : Prop | λ₁₁(E^χ) = 0：E^χ（conductor 24896）在 p = 11 的 Iwasawa λ 不变量为零。 |
| `BSD/Sha11_389.lean:204` | `lambda_twist_zero_389` | lambda_twist_zero_389 : LambdaTwistZero389 | λ₁₁(E^χ) = 0 的数值-解析证据挂账（rank 0 + T⁰ ≡ 10 mod 11 ≠ 0）。 |
| `BSD/Sha11_389.lean:207` | `LambdaEKTwo389` | LambdaEKTwo389 : Prop | λ₁₁(E/K) = 2：E/K 在 K 的 cyclotomic Z₁₁-扩张上的 Iwasawa λ 不变量为二。 |
| `BSD/Sha11_389.lean:210` | `lambda_ek_add_of_decomp` | lambda_ek_add_of_decomp : L11OrderTwo389 → LambdaTwistZero389 → LambdaEKTwo389 | Iwasawa 特征分解（axiom，文献事实）：λ₁₁(E/K) = λ₁₁(E) + λ₁₁(E^χ)。 |
| `BSD/Sha11_389.lean:248` | `LEKChi2Nonzero389` | LEKChi2Nonzero389 : Prop | — |
| `BSD/Sha11_389.lean:251` | `l_ek_chi2_nonzero_389` | l_ek_chi2_nonzero_389 : LEKChi2Nonzero389 | L(E/K,χ²,1) ≠ 0 的挂账实例（χ₃² 真类数值核验已闭合，conductor 700200 数值判定）。 |
| `BSD/Sha11_389.lean:254` | `ResidualIrreducible389` | ResidualIrreducible389 : Prop | ρ̄_{E,11} 不可约（Theorem A 假设第 3 项）：389a 类仅一条曲线 ⟹ E[11] 无 11-同源。 |
| `BSD/Sha11_389.lean:257` | `residual_irreducible_389` | residual_irreducible_389 : ResidualIrreducible389 | ρ̄_{E,11} 不可约的挂账实例（389a 类仅一条曲线论据）。 |
| `BSD/Sha11_389.lean:260` | `NSquarefree389` | NSquarefree389 : Prop | N⁻ 无平方（Theorem A 假设第 4 项）：(−2/389) = −1 ⟹ 389 inert in K ⟹ N⁻ = 389（素数）。 |
| `BSD/Sha11_389.lean:263` | `n_squarefree_389` | n_squarefree_389 : NSquarefree389 | N⁻ 无平方的挂账实例（(−2/389) = −1 已核验）。 |
| `BSD/Sha11_389.lean:266` | `RamifiedAtQ389` | RamifiedAtQ389 : Prop | ρ̄_{E,11} 在 q = 389 = N⁻ 分歧（Theorem A 假设第 5 项）：389 \| N 坏素（乘性归约）。 |
| `BSD/Sha11_389.lean:269` | `ramified_at_q_389` | ramified_at_q_389 : RamifiedAtQ389 | ρ̄_{E,11} 在 389 分歧的挂账实例（389 \| N 坏素）。 |
| `BSD/Sha11_389.lean:276` | `kato_nonzero_of_theta_order` | kato_nonzero_of_theta_order : LTwistNonzero389 → LEKChi2Nonzero389 → ResidualIrreducible389 → NSquarefree389 → RamifiedAtQ389 → ThetaOrderTwo389 → KatoNonzero389 | CH22 §5 主定理公式：Thm-A 假设 ∧ ord_T Θ_{f/K} = 2 ⟹ κ_{α,α⁻¹} ≠ 0。 （κ 的 derived p-adic height = 非零常数 × Θ 前导系数 × √(L(E/K,χ²,1))； 前导系数非零由 ord_T = 2 与 Thm-A 假设（尤其 L(E/K,χ²,1) ≠ 0）保证。） |
| `BSD/Sha11_389.lean:281` | `sel_dim_two_of_kato_nonzero` | sel_dim_two_of_kato_nonzero : LTwistNonzero389 → LEKChi2Nonzero389 → ResidualIrreducible389 → NSquarefree389 → RamifiedAtQ389 → KatoNonzero389 → SelDim Curve389a1 11 = 2 | CH22 Corollary C：Thm-A 假设 ∧ κ_{α,α⁻¹} ≠ 0 ⟹ dim Sel(ℚ,V₁₁E) = 2。 |
| `BSD/Sha11_389.lean:312` | `points_independent_q_389` | points_independent_q_389 : PointsIndependentQ389 | 数据锚点：P₁、P₂ 在 E(ℚ)/tors 中线性无关且非扭点。数值依据（G3/G4，2026-10-16）： · 独立：Sage regulator(precision=200) 高度配对矩阵 [[0.686667083305587, 0.268478098806726],[0.268478098806726, 0.327000773651605]]， det = 0.152460177943144（Python NT/Sage/M |
| `BSD/Sha11_389.lean:343` | `sel2_order_le_four_389` | sel2_order_le_four_389 : SelPOrder Curve389a1 2 ≤ 4 | *2-下降上界**：`#Sel₂(389a1) ≤ 4`，即 `dim_{F₂} Sel₂ ≤ 2`——"没有第四个类"。 **口径（2026-12-19 收紧，§37.24）**：这里只挂**上界**，不挂等式。 下界 `4 ≤ #Sel₂` 是**定理**（`BSD.Sel2LowerBound.four_le_sel2_order_389`， 只用两独立点 + descent 阶关系 + `#Ш[2] ≥ 1`）。于是 `#Sel |
| `BSD/Sha11_389.lean:489` | `RegHighPrecision389` | RegHighPrecision389 : Prop | Reg(389a1) = 0.15246017794314375162...（Sage 200 位，四源一致 ~10⁻¹⁹；G2a 判别 Reg 误差 不再主导）。 |
| `BSD/Sha11_389.lean:492` | `reg_high_precision_389` | reg_high_precision_389 : RegHighPrecision389 | Reg 高精度挂账实例（Sage regulator(precision=200) + 高度配对 det，三方一致数值）。 |
| `BSD/ShaFreeLayer.lean:167` | `card_square_of_nondegenerate_alternating` | card_square_of_nondegenerate_alternating {G : Type*} [AddCommGroup G] [Fintype G] | *Cassels 平方结论（axiom 挂账）**：非退化交错配对 ⟹ \|G\| 是平方。 数学内容：有限阿贝尔群 G 上的非退化交错配对 ⟹ \|G\| = k²。 经典证明：Sylow 分解 + 双曲分解归纳 \|G\| = \|⟨x⟩\|² · \|⟨x⟩^⊥/⟨x⟩\|。 （完整 Lean 真证列为阶段 E 后续工程项；此处挂账以闭合免费层陈述。） |
| `BSD/ShaFreeLayer.lean:175` | `Ediv2_389` | Ediv2_389 : Type | E(K)/2E(K)（389a1，K = E[2] 分裂域）。数值：torsion 平凡 + rank 2 ⟹ \|E(K)/2E(K)\| = 2^2 = 4（LMFDB 389a1 + Probe389 三次域复算）。 |
| `BSD/ShaFreeLayer.lean:176` | `Ediv2_389_group` | Ediv2_389_group : AddCommGroup Ediv2_389 | — |
| `BSD/ShaFreeLayer.lean:178` | `Ediv2_389_fintype` | Ediv2_389_fintype : Fintype Ediv2_389 | — |
| `BSD/ShaFreeLayer.lean:180` | `Ediv2_389_card` | Ediv2_389_card : Fintype.card Ediv2_389 = 4 | — |
| `BSD/ShaFreeLayer.lean:184` | `Sel2_389` | Sel2_389 : Type | Sel₂(389a1)。数值：\|Sel₂\| = 4 = 2^rank（Probe389/sel2_final.py 三次域复算，与 Magma 手册例 H133E28 一致）。 |
| `BSD/ShaFreeLayer.lean:185` | `Sel2_389_group` | Sel2_389_group : AddCommGroup Sel2_389 | — |
| `BSD/ShaFreeLayer.lean:187` | `Sel2_389_fintype` | Sel2_389_fintype : Fintype Sel2_389 | — |
| `BSD/ShaFreeLayer.lean:189` | `Sel2_389_card` | Sel2_389_card : Fintype.card Sel2_389 = 4 | — |
| `BSD/ShaFreeLayer.lean:192` | `Sha2_389` | Sha2_389 : Type | Ш[2](E/K)。 |
| `BSD/ShaFreeLayer.lean:193` | `Sha2_389_group` | Sha2_389_group : AddCommGroup Sha2_389 | — |
| `BSD/ShaFreeLayer.lean:195` | `Sha2_389_fintype` | Sha2_389_fintype : Fintype Sha2_389 | — |
| `BSD/ShaFreeLayer.lean:200` | `descent2_f` | descent2_f : Ediv2_389 →+ Sel2_389 | descent 正合列 0 → E(K)/2E(K) → Sel₂ → Ш[2] → 0（389a1）： 映射与正合性挂账（descent 理论的标准结构）。 |
| `BSD/ShaFreeLayer.lean:201` | `descent2_g` | descent2_g : Sel2_389 →+ Sha2_389 | — |
| `BSD/ShaFreeLayer.lean:202` | `descent2_f_injective` | descent2_f_injective : Function.Injective descent2_f | — |
| `BSD/ShaFreeLayer.lean:203` | `descent2_g_surjective` | descent2_g_surjective : Function.Surjective descent2_g | — |
| `BSD/ShaFreeLayer.lean:204` | `descent2_exact` | descent2_exact : AddMonoidHom.range descent2_f = AddMonoidHom.ker descent2_g | — |
| `BSD/Stage2/RankTwoExclusion.lean:72` | `rootNumberE` | rootNumberE : Int | Global root number of E = 37a1/Q. mathlib has no root-number theory; upgrade path: automorphic L functions / modular forms. |
| `BSD/Stage2/RankTwoExclusion.lean:75` | `rootNumberE5` | rootNumberE5 : Int | Global root number of the quadratic twist E^5/Q. |
| `BSD/Stage2/RankTwoExclusion.lean:78` | `rootNumberK` | rootNumberK : Int | Global root number of E/K, K = Q(sqrt 5) (base change). |
| `BSD/Stage2/RankTwoExclusion.lean:81` | `rootNumberE_eq_neg_one` | rootNumberE_eq_neg_one : rootNumberE = -1 | epsilon(E) = -1: L(E,s) has odd functional-equation sign. |
| `BSD/Stage2/RankTwoExclusion.lean:87` | `rootNumberE5_eq_one` | rootNumberE5_eq_one : rootNumberE5 = 1 | epsilon(E^5) = +1: chi_5 primitive (D_K = 5 = conductor), chi_5 even (chi_5(-1) = 1), gcd(N_E, 5) = gcd(37,5) = 1, so no local correction terms: epsilon(E^5) = epsilon(E) * chi_5(N_E) = (-1)*(-1) = +1. Numerically cross- |
| `BSD/Stage2/RankTwoExclusion.lean:92` | `rootNumberK_eq_neg_one` | rootNumberK_eq_neg_one : rootNumberK = -1 | epsilon(E/K) = -1: product rule epsilon(E/K) = epsilon(E)*epsilon(E^5) = (-1)*(+1). Numerical consistency is a theorem below (rootNumberK_from_product); the rule itself stays an axiom. |
| `BSD/Stage2/RankTwoExclusion.lean:95` | `zeroOrderE` | zeroOrderE : Nat | ord_1 L(E, s): order of vanishing at the center s = 1. |
| `BSD/Stage2/RankTwoExclusion.lean:98` | `zeroOrderE5` | zeroOrderE5 : Nat | ord_1 L(E^5, s). |
| `BSD/Stage2/RankTwoExclusion.lean:101` | `analyticZeroOrder` | analyticZeroOrder : Nat | ord_1 L(E/K, s), the analytic side of the analytic rank of E/K. |
| `BSD/Stage2/RankTwoExclusion.lean:105` | `parity_neg_one` | parity_neg_one : forall {eps : Int} {r : Nat}, eps = -1 -> exists k : Nat, r = 2 * k + 1 | Functional-equation parity: a global root number -1 forces odd order. Upgrade path: functional equation of the completed L-function. |
| `BSD/Stage2/RankTwoExclusion.lean:109` | `parity_pos_one` | parity_pos_one : forall {eps : Int} {r : Nat}, eps = 1 -> exists k : Nat, r = 2 * k | Functional-equation parity: a global root number +1 forces even order (zero allowed). |
| `BSD/Stage2/RankTwoExclusion.lean:113` | `zeroOrder_additivity` | zeroOrder_additivity : analyticZeroOrder = zeroOrderE + zeroOrderE5 | Artin decomposition: ord_1 L(E/K) = ord_1 L(E) + ord_1 L(E^5) (base change of E to K = Q(sqrt 5), L(E/K) = L(E)*L(E^5)). |
| `BSD/Stage2/RankTwoExclusion.lean:119` | `zeroOrderE5_eq_zero_of_L_E5_one_ne_zero` | zeroOrderE5_eq_zero_of_L_E5_one_ne_zero : LSeries5.L_E5 1 ≠ 0 -> zeroOrderE5 = 0 | Bridge: a nonzero center value forces order 0 (analyticity + Taylor expansion around s = 1). Instantiates with the closed theorem LSeries5.L_E5_one_ne_zero. Kept only as a numerical double-check: the parity argument alre |
| `BSD/SymmetryClosure.lean:37` | `zeroOrderE_79` | zeroOrderE_79 : ℕ | 解析秩（ℚ 侧）。数据：LMFDB 79a1 解析秩 1。 |
| `BSD/SymmetryClosure.lean:40` | `zeroOrderE5_79` | zeroOrderE5_79 : ℕ | 解析秩（E⁵ 侧）。数据：LMFDB 79a1 的 χ 扭解析秩 1。 |
| `BSD/SymmetryClosure.lean:43` | `zeroOrderE_79_eq_one` | zeroOrderE_79_eq_one : zeroOrderE_79 = 1 | 数据层：zeroOrderE_79 = 1。 |
| `BSD/SymmetryClosure.lean:46` | `zeroOrderE5_79_eq_one` | zeroOrderE5_79_eq_one : zeroOrderE5_79 = 1 | 数据层：zeroOrderE5_79 = 1。 |
| `BSD/SymmetryClosure.lean:49` | `Lprime_E_79` | Lprime_E_79 : ℝ | 中心一阶导数（ℚ 侧）。 |
| `BSD/SymmetryClosure.lean:52` | `Lprime_E5_79` | Lprime_E5_79 : ℝ | 中心一阶导数（E⁵ 侧）。 |
| `BSD/SymmetryClosure.lean:55` | `Lpp_EK_79` | Lpp_EK_79 : ℝ | 中心二阶导数（K 侧）。 |
| `BSD/SymmetryClosure.lean:59` | `Lprime_E_79_pos` | Lprime_E_79_pos : 0 < Lprime_E_79 | 分量正性（ℚ 侧）：L′(E,1) > 0。数学依据：通道 B 无条件符号 （零自由区域 + IVT 保号），区间算术纠缠积闭证佐证。 |
| `BSD/SymmetryClosure.lean:62` | `Lprime_E5_79_pos` | Lprime_E5_79_pos : 0 < Lprime_E5_79 | 分量正性（E⁵ 侧）：L′(E⁵,1) > 0。 |
| `BSD/SymmetryClosure.lean:67` | `leibniz_11_79` | leibniz_11_79 : Lpp_EK_79 = (2 : ℝ) * Lprime_E_79 * Lprime_E5_79 | (1,1) 型 Leibniz 消去（L_fun_structure 的 79a1 实例化）： L″(E/K,1) = 2·L′(E,1)·L′(E⁵,1)（因 L(E,1)=L(E⁵,1)=0）。 数学上即 `BSD.LeibnizReduction.leibniz_11_second_object` 的实例；挂账。 |
| `BSD/SymmetryClosure.lean:70` | `rankE_79` | rankE_79 : ℕ | 代数秩对象层（ℚ 侧）。 |
| `BSD/SymmetryClosure.lean:73` | `rankE5_79` | rankE5_79 : ℕ | 代数秩对象层（E⁵ 侧）。 |
| `BSD/SymmetryClosure.lean:76` | `rankEK_79` | rankEK_79 : ℕ | 代数秩对象层（K 侧）。 |
| `BSD/SymmetryClosure.lean:79` | `rank_additivity_79` | rank_additivity_79 : rankEK_79 = rankE_79 + rankE5_79 | 秩加法（特征分解）：rank E(K) = rank E(ℚ) + rank E⁵(ℚ)。 |
| `BSD/SymmetryClosure.lean:82` | `rank_E_79_one` | rank_E_79_one : rankE_79 = 1 | Kolyvagin（ℚ 侧）：解析秩 1 ⟹ 代数秩 1。 |
| `BSD/SymmetryClosure.lean:85` | `rank_E5_79_one` | rank_E5_79_one : rankE5_79 = 1 | Kolyvagin（E⁵ 侧）：解析秩 1 ⟹ 代数秩 1。 |
| `BSD/SymmetryClosure.lean:88` | `ShaFiniteE_79` | ShaFiniteE_79 : Prop | Sha 有限性命题（ℚ 侧）。 |
| `BSD/SymmetryClosure.lean:91` | `ShaFiniteE5_79` | ShaFiniteE5_79 : Prop | Sha 有限性命题（E⁵ 侧）。 |
| `BSD/SymmetryClosure.lean:94` | `ShaFiniteEK_79` | ShaFiniteEK_79 : Prop | Sha 有限性命题（K 侧）。 |
| `BSD/SymmetryClosure.lean:97` | `sha_finite_E_79` | sha_finite_E_79 : ShaFiniteE_79 | Kolyvagin 有限性（ℚ 侧）：解析秩 ≤ 1 ⟹ Sha(E/ℚ) 有限。 |
| `BSD/SymmetryClosure.lean:100` | `sha_finite_E5_79` | sha_finite_E5_79 : ShaFiniteE5_79 | Kolyvagin 有限性（E⁵ 侧）：解析秩 ≤ 1 ⟹ Sha(E⁵/ℚ) 有限。 |
| `BSD/SymmetryClosure.lean:103` | `sha_finite_EK_79_of_descent` | sha_finite_EK_79_of_descent : ShaFiniteE_79 → ShaFiniteE5_79 → ShaFiniteEK_79 | 二次 descent：两侧 Sha 有限 ⟹ Sha(E/K) 有限。 |
| `BSD/SymmetryFormula4.lean:46` | `zeroOrderE_f4` | zeroOrderE_f4 : ℕ | 解析秩（ℚ 侧）：r₁ = ord L(E,1)。 |
| `BSD/SymmetryFormula4.lean:49` | `zeroOrderE5_f4` | zeroOrderE5_f4 : ℕ | 解析秩（E⁵ 侧）：r_χ = ord L(E⁵,1)。 |
| `BSD/SymmetryFormula4.lean:52` | `zeroOrderEK_f4` | zeroOrderEK_f4 : ℕ | 解析秩（K 侧）：ord L(E/K,1)。 |
| `BSD/SymmetryFormula4.lean:55` | `rootE_f4` | rootE_f4 : ℤ | 根数（ℚ 侧）：ε(E)。 |
| `BSD/SymmetryFormula4.lean:58` | `rootE5_f4` | rootE5_f4 : ℤ | 根数（E⁵ 侧）：ε(E⁵) = ε(E⊗χ)。 |
| `BSD/SymmetryFormula4.lean:61` | `LppEK_f4` | LppEK_f4 : ℝ | 中心二阶导数（K 侧）：L″(E/K,1)。 |
| `BSD/SymmetryFormula4.lean:64` | `chi_NE_f4` | chi_NE_f4 : ℤ | χ(N_E)：特征在导子处的取值（twist 根数公式输入）。 |
| `BSD/SymmetryFormula4.lean:67` | `chi_neg_f4` | chi_neg_f4 : ℤ | χ(−1)（twist 根数公式输入）。 |
| `BSD/SymmetryFormula4.lean:70` | `local_f4` | local_f4 : ℤ | 局部修正因子（twist 根数公式输入；好素处 = 1，坏素分歧处非平凡）。 |
| `BSD/SymmetryFormula4.lean:75` | `l_fun_decomposition_f4` | l_fun_decomposition_f4 : zeroOrderEK_f4 = zeroOrderE_f4 + zeroOrderE5_f4 | (1) L 分解：ord L(E/K,1) = ord L(E,1) + ord L(E⁵,1)（Artin 分解，定理级挂账）。 |
| `BSD/SymmetryFormula4.lean:78` | `bsd_parity_f4` | bsd_parity_f4 : rootE_f4 = (-1 : ℤ) ^ zeroOrderE_f4 | (2) BSD 奇偶性（ℚ 侧）：ε(E) = (−1)^{ord L(E,1)}（自对偶 L 函数，定理级挂账）。 |
| `BSD/SymmetryFormula4.lean:81` | `bsd_parity5_f4` | bsd_parity5_f4 : rootE5_f4 = (-1 : ℤ) ^ zeroOrderE5_f4 | (2) BSD 奇偶性（E⁵ 侧）：ε(E⁵) = (−1)^{ord L(E⁵,1)}。 |
| `BSD/SymmetryFormula4.lean:84` | `twist_root_number_f4` | twist_root_number_f4 : rootE5_f4 = rootE_f4 * chi_NE_f4 * chi_neg_f4 * local_f4 | (3) twist 根数公式：ε(E⊗χ) = ε(E)·χ(N_E)·χ(−1)·(局部修正)（联系链 5.3，定理级挂账）。 |
| `BSD/SymmetryFormula4.lean:89` | `lpp_pos_iff_root_prod_f4` | lpp_pos_iff_root_prod_f4 : (0 < LppEK_f4) ↔ | 组装 axiom：(3) 式核心——L″(E/K,1) > 0 ⟺ 零阶分量根数积 = +1。 数学来源：联系链 5.1（r=0 时中心值符号 = 根数；r=1 时 L′>0， Gross–Zagier 高度正定；r=2 时 L″/2>0，通道 B）+ 5.2 卷积；定理级挂账。 |
| `BSD/SymmetryFormula4.lean:139` | `zeroOrderE_79_f4` | zeroOrderE_79_f4 : zeroOrderE_f4 = 1 | 数据层：79a1 的 ℚ 侧解析秩 = 1（LMFDB）。 |
| `BSD/SymmetryFormula4.lean:142` | `zeroOrderE5_79_f4` | zeroOrderE5_79_f4 : zeroOrderE5_f4 = 1 | 数据层：79a1 的 E⁵ 侧解析秩 = 1（LMFDB）。 |
| `BSD/SymmetryFormula4.lean:146` | `chi_NE_79_f4` | chi_NE_79_f4 : chi_NE_f4 = 1 | 数据层：χ(N_E) = χ(79) = 1（K = ℚ(√5)，χ = (5/·)； 二次互反 (5/79) = (79/5) = (4/5) = 1）。 |
| `BSD/SymmetryFormula4.lean:149` | `chi_neg_79_f4` | chi_neg_79_f4 : chi_neg_f4 = 1 | 数据层：χ(−1) = 1（实二次域 K = ℚ(√5)，χ(−1) = +1）。 |
| `BSD/SymmetryFormula4.lean:152` | `local_79_f4` | local_79_f4 : local_f4 = 1 | 数据层：局部修正 = 1（N_E = 79 与 cond(χ) = 5 互素，好素处无修正）。 |
| `BSD/SymmetryFormula4.lean:183` | `lpp_EK_79_ident_f4` | lpp_EK_79_ident_f4 : LppEK_f4 = BSD.SymmetryClosure.Lpp_EK_79 | 与 SymmetryClosure（Leibniz 纠缠积通道）合流：L″(E/K,1) 是同一对象。 （(4) 通道与纠缠积通道对 79a1 给出同一正性结论。） |
| `BSD/SymmetryFormula4.lean:194` | `zeroOrderE_389_f4` | zeroOrderE_389_f4 : zeroOrderE_f4 = 2 | 数据层：389a1 的 ℚ 侧解析秩 = 2（LMFDB / Sage 五算法 + L″ 数值 1.518633， Probe389/probe389_summary.md §1.3、§2）。 |
| `BSD/SymmetryFormula4.lean:197` | `zeroOrderE5_389_f4` | zeroOrderE5_389_f4 : zeroOrderE5_f4 = 0 | 数据层：389a1 的 E⁵ 侧解析秩 = 0。 |
| `BSD/SymmetryFormula4.lean:200` | `chi_NE_389_f4` | chi_NE_389_f4 : chi_NE_f4 = 1 | 数据层：χ₅(−389) = +1（(5/389) = (389/5) = (4/5) = 1；χ₅(−1) = +1 实二次域）。 |
| `BSD/SymmetryFormula4.lean:203` | `chi_neg_389_f4` | chi_neg_389_f4 : chi_neg_f4 = 1 | 数据层：χ₅(−1) = +1（实二次域 K = ℚ(√5)）。 |
| `BSD/SymmetryFormula4.lean:206` | `local_389_f4` | local_389_f4 : local_f4 = 1 | 数据层：局部修正 = 1（gcd(N_E, 5) = 1，χ 在 389 非分歧，无局部修正）。 |
| `BSD/SymmetryReduction.lean:43` | `rankE` | rankE : ℕ | 代数秩对象层（ℚ 侧）。与 `BSD.Positivity.zeroOrderE` 同类：对象层符号， 数值真值由外部数学给出；Lean 内无代数数论库，挂账。 |
| `BSD/SymmetryReduction.lean:46` | `rankE5` | rankE5 : ℕ | 代数秩对象层（E⁵ 侧）。 |
| `BSD/SymmetryReduction.lean:49` | `rankEK` | rankEK : ℕ | 代数秩对象层（K 侧）。 |
| `BSD/SymmetryReduction.lean:53` | `rank_additivity` | rank_additivity : rankEK = rankE + rankE5 | 秩加法对称（挂账 axiom，数学定理）：rank E(K) = rank E(ℚ) + rank E⁵(ℚ)。 E(K) ≅ E(ℚ) ⊕ E⁵(ℚ)（Gal(K/ℚ) 二次特征分解）——标准定理（无条件）。 |
| `BSD/SymmetryReduction.lean:56` | `ShaFiniteE` | ShaFiniteE : Prop | Sha 有限性命题（对象层 ℚ 侧）。数学语义：Tate–Shafarevich 群 Sha(E/ℚ) 整体有限。 |
| `BSD/SymmetryReduction.lean:59` | `ShaFiniteE5` | ShaFiniteE5 : Prop | Sha 有限性命题（对象层 E⁵ 侧）。 |
| `BSD/SymmetryReduction.lean:62` | `ShaFiniteEK` | ShaFiniteEK : Prop | Sha 有限性命题（对象层 K 侧）。 |
| `BSD/SymmetryReduction.lean:68` | `rank_E_one_of_analytic_one` | rank_E_one_of_analytic_one : BSD.Positivity.zeroOrderE = 1 → rankE = 1 | Kolyvagin（挂账，数学定理）：解析秩 ≤ 1 ⟹ rank E(ℚ) = ord，且 Sha(E/ℚ) 有限。 模曲线类内已证（欧拉系统）；Lean 缺相应理论挂账。 |
| `BSD/SymmetryReduction.lean:71` | `rank_E5_one_of_analytic_one` | rank_E5_one_of_analytic_one : BSD.Positivity.zeroOrderE5 = 1 → rankE5 = 1 | Kolyvagin（镜像，E⁵ 侧）。 |
| `BSD/SymmetryReduction.lean:74` | `sha_finite_E_of_rank_le_one` | sha_finite_E_of_rank_le_one : BSD.Positivity.zeroOrderE ≤ 1 → ShaFiniteE | Kolyvagin 有限性（ℚ 侧）：解析秩 ≤ 1 ⟹ Sha(E/ℚ) 有限。 |
| `BSD/SymmetryReduction.lean:77` | `sha_finite_E5_of_rank_le_one` | sha_finite_E5_of_rank_le_one : BSD.Positivity.zeroOrderE5 ≤ 1 → ShaFiniteE5 | Kolyvagin 有限性（E⁵ 侧）：解析秩 ≤ 1 ⟹ Sha(E⁵/ℚ) 有限。 |
| `BSD/SymmetryReduction.lean:82` | `sha_finite_EK_of_descent` | sha_finite_EK_of_descent : ShaFiniteE → ShaFiniteE5 → ShaFiniteEK | 二次 descent（挂账，数学定理）：两侧 Sha 有限 ⟹ Sha(E/K) 有限。 正合列 0 → Sel(E,ℚ,p^∞) → Sel(E/K,p^∞) → Sel(E⁵,ℚ,p^∞) → 0 （坏 p 处有限修正）；两侧有限性经正合列给出整体有限。 |
| `BSD/WeakMWAxiom.lean:39` | `weakMW_389` | weakMW_389 : WeakMW | *389a1 的弱 Mordell–Weil（外部定理，挂账）**：`MW389 ⧸ 2·MW389` 有限。 换成 `Module.Finite ℤ MW389` 需要 2-下降 + 高度机器，后者已在本仓库做完 （`BSD.ParaFull.mw_finite_of_hquot`），故本文件只挂这一条。 |
| `BSD/ZeroGap/ZeroGap.lean:51` | `Lambda` | Lambda : ℝ → ℝ | Complete L-function Λ(s) on the real axis (N^{s/2}·Γ(s)·L(s) for E/K; positive Γ/N-factors on the axis). |
| `BSD/ZeroGap/ZeroGap.lean:55` | `c0` | c0 : ℝ | Central Taylor coefficient c₀ = Λ⁽ᵏ⁾(1)/k! at the rank-2 center (k = 2): c₀ = Λ″(1)/2. |
| `BSD/ZeroGap/ZeroGap.lean:59` | `c0_pos` | c0_pos : 0 < c0 | Positivity of the central coefficient (component positivity: L″(E/K,1) > 0 — P*, unconditional channel). |
| `BSD/ZeroGap/ZeroGap.lean:64` | `gamma0` | gamma0 : ℝ | Height of the NEAREST NON-CENTRAL zero: γ₀ = min { \|γ\| : ρ = 1 + iγ a zero of Λ, γ ≠ 0 } (zeros of a cuspidal L are infinite and discrete; existence is UNCONDITIONAL, axiomatized as debt). |
| `BSD/ZeroGap/ZeroGap.lean:67` | `gamma0_pos` | gamma0_pos : 0 < gamma0 | γ₀ > 0: a non-central zero exists. |
| `BSD/ZeroGap/ZeroGap.lean:72` | `hadamardSum` | hadamardSum : ℝ → ℝ | Hadamard sum term as an object function: S(δ) := (1/2)·Σ_{γ≠0} log(1 + δ²/γ²). (The infinite sum is axiomatized; convergence is unconditional — Hadamard.) |
| `BSD/ZeroGap/ZeroGap.lean:75` | `err` | err : ℝ → ℝ | Error term in the Hadamard logarithmic identity. |
| `BSD/ZeroGap/ZeroGap.lean:78` | `delta0` | delta0 : ℝ | Selected real-axis shift δ₀ (fixed by the numeric pipeline). |
| `BSD/ZeroGap/ZeroGap.lean:81` | `delta0_pos` | delta0_pos : 0 < delta0 | δ₀ > 0. |
| `BSD/ZeroGap/ZeroGap.lean:84` | `U` | U : ℝ | Upper bound for log Λ(1+δ₀) − log c₀ − 2·log δ₀ (numeric 档). |
| `BSD/ZeroGap/ZeroGap.lean:87` | `U_pos` | U_pos : 0 < U | U > 0. |
| `BSD/ZeroGap/ZeroGap.lean:90` | `E` | E : ℝ | Error bound for the Hadamard identity at δ₀ (numeric 档). |
| `BSD/ZeroGap/ZeroGap.lean:93` | `E_pos` | E_pos : 0 < E | E > 0. |
| `BSD/ZeroGap/ZeroGap.lean:99` | `hadamard_log_eq` | hadamard_log_eq (δ : ℝ) : Real.log (Lambda (1 + δ)) = Real.log c0 + 2 * Real.log δ + hadamardSum δ + err δ | Hadamard logarithmic identity at the rank-2 center (k = 2): log Λ(1+δ) = log c₀ + 2·log δ + S(δ) + err(δ). |
| `BSD/ZeroGap/ZeroGap.lean:103` | `err_bound` | err_bound (δ : ℝ) : \|err δ\| ≤ E | Error bound: \|err(δ)\| ≤ E at the selected δ₀. |
| `BSD/ZeroGap/ZeroGap.lean:107` | `U_bound` | U_bound : Real.log (Lambda (1 + delta0)) - Real.log c0 - 2 * Real.log delta0 ≤ U | Numeric upper bound at δ₀: log Λ(1+δ₀) − log c₀ − 2·log δ₀ ≤ U. |
| `BSD/ZeroGap/ZeroGap.lean:111` | `hadamardSum_single_le` | hadamardSum_single_le (δ : ℝ) : (1 / 2 : ℝ) * Real.log (1 + δ ^ 2 / gamma0 ^ 2) ≤ hadamardSum δ | The nearest-zero single term is ≤ the full Hadamard sum (every other term is ≥ 0, so the sum dominates its largest term). |
| `BSD/_check_1b.lean:30` | `ap5_satake` | ap5_satake (p : ℕ) (hp : Nat.Prime p) : ∃ α β : ℂ, (α + β : ℂ) = (ap5_prime_coeff p : ℂ) ∧ α * β = (p : ℂ) ∧ | Deligne（Weil 猜想）对 E⁵：好素 p 处 Satake 参数 α_p, β_p 存在， α_p + β_p = a_p(E⁵)，α_p β_p = p，‖α_p‖ = ‖β_p‖ = √p。 升级路径：Deligne 定理（与 ramanujan_ap_E 同级，永久 axiom 风险）。 注：由 ‖α‖ = ‖β‖ = √p 可推出 \|a_p\| ≤ 2√p（三角不等式），素幂界即由此出。 |
| `OrderPreservingBijection/HeatKernelConvolution.lean:28` | `sphericalPoint` | sphericalPoint (z w : ManifoldM) (r θ : ℝ) : ManifoldM | Spherical coordinate point constructor (opaque, to be instantiated later). |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:354` | `gammaEnum` | gammaEnum : ℕ → SL2C | Γ = PSL₂(O_K) 的可数枚举（opaque）。 Γ 是可数群（O_K 是有限生成 Z-模），故可用 ℕ 枚举。 gammaEnum n = Γ 的第 n 个元素（作为 SL₂(ℂ) 中矩阵的代表）。 完整具体化需定义 O_K = Z[(1+√5)/2] 和 PSL₂(O_K) 的枚举，成本高，当前保持 opaque。 |
| `OrderPreservingBijection/MollifiedFunction.lean:17` | `ellipticWeight` | ellipticWeight : ℝ → ℂ | 椭圆类权重（opaque，无定义体）：w(ℓ) 是特征长度为 ℓ 的椭圆共轭类的权重， 由椭圆共轭类的几何（旋转角、中心化子体积）决定。 注意：这是本文件仅存的未解释常数。它不引入 sorryAx（opaque 无定义体）， 但任何关于其数值的断言都没有依据——权重公式（中心化子体积的 Haar 测度）尚未形式化。 |
| `OrderPreservingBijection/stage_4.lean:77` | `CocompactQuotientHypothesis` | CocompactQuotientHypothesis : Prop | ! ### 机制 A 的几何前提（显式挂账） 下面这条 `opaque` 命题是本工程**唯一**的几何外部输入：Γ ⊂ Isom(ℍ³) 余紧、无抛物元， 使 M = ℍ³/Γ 为紧致双曲三流形，因而 Δ 的谱纯离散。 为什么必须显式化（2026-11-22 的修正）：`ManifoldM := UpperHalfSpace3` 是**覆盖空间** ℍ³ 本身，商 Γ\ℍ³ 从未显式化（见 `ManifoldInfrastructur |
| `OrderPreservingBijection/stage_4.lean:448` | `scatteringMatrixLogDerivative` | scatteringMatrixLogDerivative : ℂ → ℂ | 散射矩阵的对数导数（opaque）：(φ'/φ)(s)，φ 为 Eisenstein 级数散射矩阵。 散射矩阵满足函数方程 φ(s)φ(1-s)=1，故 (φ'/φ)(1/2+ir) 关于 r 为偶函数。 散射矩阵极点仅位于负偶数，只对应 ζ 平凡零点。 |
| `OrderPreservingBijection/stage_4.lean:867` | `shimuraKernel` | shimuraKernel : ManifoldM → ManifoldX → ℂ | Shimura 提升核（opaque，类型化）：Θ(z, w)，z ∈ M（三维），w ∈ X（二维）。 第一个参数是目标流形 ManifoldM 的点，第二个参数是源流形 ManifoldX 的点。 Shimura 提升核是 Jacquet-Langlands 对应的积分核实现： (U f)(z) = ∫_X Θ(z, w) f(w) dw |
| `OrderPreservingBijection/stage_4.lean:916` | `jlSpectrumMap` | jlSpectrumMap : ℕ → ℕ | JL 谱映射（抽象不透明常量）。 φ : ℕ → ℕ 将三维双曲流形 M 的离散谱索引 映射到四元数代数曲面 X 的 Maass 谱索引。 |
| `OrderPreservingBijection/stage_4.lean:1456` | `transferOperator` | transferOperator : ℝ → (ℝ → ℂ) → (ℝ → ℂ) → ℂ | 测地流转移算子（opaque）： L_t: L²(M) → L²(M)，由测地流 φ_t 诱导的 Perron-Frobenius 转移算子。 对观测函数 f，(L_t f)(x) = f(φ_t x)（或其加权版本）。 转移算子是动力系统谱理论的核心对象： 关联函数 C(f,g,t) = ⟨g, L_t f⟩ - ⟨g,1⟩⟨1,f⟩ 是 L_t 的矩阵元。 Dolgopyat 定理的核心是证明 L_t 在不稳定方向上有谱隙。 当前用 |
| `OrderPreservingBijection/stage_4_m.lean:55` | `laplacian_X` | laplacian_X : L2Function ManifoldX → L2Function ManifoldX | 二维 Laplacian（opaque，类型化）：Δ_X : L²(X) → L²(X)。 |
| `OrderPreservingBijection/stage_4_m.lean:305` | `scatteringMatrixLogDerivative` | scatteringMatrixLogDerivative : ℂ → ℂ | 散射矩阵的对数导数（opaque）：(φ'/φ)(s)，φ 为 Eisenstein 级数散射矩阵。 散射矩阵满足函数方程 φ(s)φ(1-s)=1，故 (φ'/φ)(1/2+ir) 关于 r 为偶函数。 散射矩阵极点仅位于负偶数，只对应 ζ 平凡零点。 |
| `OrderPreservingBijection/stage_4_m.lean:692` | `shimuraKernel` | shimuraKernel : ManifoldM → ManifoldX → ℂ | Shimura 提升核（opaque，类型化）：Θ(z, w)，z ∈ M（三维），w ∈ X（二维）。 第一个参数是目标流形 ManifoldM 的点，第二个参数是源流形 ManifoldX 的点。 Shimura 提升核是 Jacquet-Langlands 对应的积分核实现： (U f)(z) = ∫_X Θ(z, w) f(w) dw |
| `OrderPreservingBijection/stage_4_m.lean:703` | `jlSpectrumMap` | jlSpectrumMap : ℕ → ℕ | JL 谱映射（抽象不透明常量）。 φ : ℕ → ℕ 将三维双曲流形 M 的离散谱索引 映射到四元数代数曲面 X 的 Maass 谱索引。 |
| `OrderPreservingBijection/stage_4_m.lean:1147` | `transferOperator` | transferOperator : ℝ → (ℝ → ℂ) → (ℝ → ℂ) → ℂ | 测地流转移算子（opaque）： L_t: L²(M) → L²(M)，由测地流 φ_t 诱导的 Perron-Frobenius 转移算子。 对观测函数 f，(L_t f)(x) = f(φ_t x)（或其加权版本）。 转移算子是动力系统谱理论的核心对象： 关联函数 C(f,g,t) = ⟨g, L_t f⟩ - ⟨g,1⟩⟨1,f⟩ 是 L_t 的矩阵元。 Dolgopyat 定理的核心是证明 L_t 在不稳定方向上有谱隙。 当前用 |
| `OrderPreservingBijection/stage_4_m.lean:3544` | `spectral_zero_set_match` | spectral_zero_set_match : {x : ℝ \| ∃ n : ℕ, x = 1 / 4 + (maassSpecParam n)^2} = | — |
| `OrderPreservingBijection/test_det_factor.lean:28` | `intervalIndicator_mellinTransform` | intervalIndicator_mellinTransform (a b : ℝ) (ha : 0 < a) (hab : a < b) (s : ℂ) (hs : s ≠ 0) : melinTransform (intervalIndicator a b ha hab) s = | 区间指示函数的 Mellin 变换（公理，标准微积分基本定理结果）。 |
| `OrderPreservingBijection/test_interval_indicator.lean:28` | `intervalIndicator_mellinTransform` | intervalIndicator_mellinTransform (a b : ℝ) (ha : 0 < a) (hab : a < b) (s : ℂ) (hs : s ≠ 0) : melinTransform (intervalIndicator a b ha hab) s = | 区间指示函数的 Mellin 变换（公理，标准微积分基本定理结果）。 |
| `QRH/S7_1_Main.lean:126` | `N_L_lower_bound` | N_L_lower_bound : ∃ c : ℝ, 0 < c ∧ ∀ T : ℝ, 1 ≤ T → c * T * Real.log T ≤ N_L T | N_L 对数增长下界（statement）：∃c>0，N_L(T) ≥ c·T·logT。 数论件（L(s,χ5) 零点计数显式下界，S6 框架 / Riemann–von Mangoldt 方向）—— 2026-11-23 起 `N_L` 已是真实计数定义，故本条不再是「对某个未知算子成立」， 而是「对真实零点数成立」的数学命题：`c·T·log T ≤ #{ρ : L(ρ,χ₅)=0, \|Im ρ\| ≤ T}` （axiom 挂账， |
| `QRH/S7_1_Main.lean:215` | `offCriticalError` | offCriticalError (T : ℝ) : ℝ | (L4) 离线（off-critical）误差项：BGS 引理 4 机制的 L 版余项（抽象算子）。 |
| `QRH/S7_1_Main.lean:377` | `siegel_walfisz_chi5` | siegel_walfisz_chi5 : ∃ (c c' : ℝ), 0 < c ∧ 0 < c' ∧ | ! ### 2.2 (L2) Siegel–Walfisz（精确陈述；模 5 点态、无条件、子指数） 数学内容：\|Σ_{n≤x} Λ(n)χ_5(n)\| ≤ c·x·e^{−c′√log x}（x≥1；c、c′ 为正绝对常数， 模 5 固定可显式化——文档 S7.6 量化：(c, c′) = (1.70e-3, 1/√R₀≈0.3954) 口径）。 **上游真件（2026-11-25，支线接线）**：`OrderPreservingBi |
| `QRH/S7_1_Main.lean:1393` | `bgs3_pair_expansion` | bgs3_pair_expansion (δ T ε : ℝ) (hweak : WeakRealPart T zerosLChi5) : ∃ (C₁ C₂ diag prime : ℝ), 0 ≤ C₁ ∧ 0 ≤ C₂ ∧ | 引理 3（配对和展开，statement）：**固定核 `triKer`** + 弱实部假设 ⟹ A_L = 对角主项 + 素数项 + 离线误差； 对角主项 diag ≤ C_MT + C₁·ε（ε 偏差系数 C₁——n2_linkage O(ε) 联动吸收，文档 S7.4 定理 N2）； 素数项 \|prime\| ≤ 1（Montgomery–Vaughan 均值 + SW 压制，文档 S7.6）； 离线项 = `offCritical |
| `QRH/S7_1_Main.lean:1431` | `offcritLow` | offcritLow (T : ℝ) : ℝ | 离线误差的低频段（T^{3/8} 切割以下；弱实部件）。 |
| `QRH/S7_1_Main.lean:1456` | `bgs4_offcrit_low` | bgs4_offcrit_low : ∃ (R₁ : ℝ), 0 ≤ R₁ ∧ | 低频段界（引理 4(ii)，弱实部件）：\|offcritLow s\| ≤ R₁·√log s（T^{3/8} 以下项）。 **2026-11-23 口径加强**：`R₁` 改为**与 T 无关的绝对常数**（先 `∃ R₁`，再 `∀ T`）。 原写法 `∀ T, ∃ R₁` 允许常数随 T 增长，比 BGS 原文弱，且下游无法使用—— `\|offcrit\| ≤ 1` 的收尾需要同一个 R₁ 对所有 T 成立。 |
| `QRH/S7_1_Main.lean:1463` | `bgs4_offcrit_high` | bgs4_offcrit_high : ∃ (R₂ : ℝ), 0 ≤ R₂ ∧ | 高频段界（引理 4(iii)，计数件）：\|offcritHigh s\| ≤ R₂·√log s（N(T) 主项吸收）。 同 `bgs4_offcrit_low`：R₂ 为与 T 无关的绝对常数。 |
| `QRH/S7_1_Stage3.lean:729` | `pair_count_bound` | pair_count_bound (T0 : ℝ) (hT0 : 1 < T0) : ∃ Dcnt : ℝ, 0 ≤ Dcnt ∧ | 数论结构件（axiom；数学真、形式化长线）：竖直差带配对计数界。 对 δ = logT/(2π)，竖直差 \|Δ\| = \|im(z₁−z₂)\| ≤ 1/(2δ) 的配对总数 ≤ Dcnt·N_L(T)： RvM 密度 + 零点分离性 ⟹ 每零点至多 O(1) 个竖直邻居 ⟹ 总配对 O(N_Z(T))； Dcnt 对 T 一致（对数配对密度）。 |

## 编译期计算（127）

> `native_decide` 一族——信任编译器，不是信任证明
>
> 另有 290 条位于历史快照中，不计入本表，见附录 B。

| 位置 | 名称 | 内容 |
|---|---|---|
| `BSD/CoefMult389.lean:49` | `native_decide` | native_decide |
| `BSD/CoefMult389.lean:53` | `native_decide` | native_decide |
| `BSD/Count37a1.lean:34` | `native_decide` | theorem nPoints_two : nPoints 2 = 5 := by native_decide |
| `BSD/Count37a1.lean:37` | `native_decide` | theorem nPoints_three : nPoints 3 = 7 := by native_decide |
| `BSD/LPrime43.lean:44` | `native_decide` | interval_cases m <;> native_decide |
| `BSD/LPrime43.lean:531` | `native_decide` | have ha1 : aE43 1 = 1 := by native_decide |
| `BSD/LPrime43.lean:532` | `native_decide` | have ha2 : aE43 2 = -2 := by native_decide |
| `BSD/LPrime43.lean:533` | `native_decide` | have ha3 : aE43 3 = -2 := by native_decide |
| `BSD/LSeries389.lean:85` | `native_decide` | · have h := (by native_decide : ∀ m ∈ Finset.range 801, \|(aE389 m : ℤ)\| ≤ 2 * m) |
| `BSD/LSeries5.lean:532` | `native_decide` | have hq : ((1017 : ℚ) / 1250) ^ 801 < (1 : ℚ) / 10 ^ 60 := by native_decide |
| `BSD/LSeries5.lean:650` | `native_decide` | · have h := (by native_decide : ∀ m ∈ Finset.range 801, \|(aE5 m : ℤ)\| ≤ 2 * m) |
| `BSD/LSeries5.lean:782` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 1 := by native_decide |
| `BSD/LSeries5.lean:791` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 2 := by native_decide |
| `BSD/LSeries5.lean:801` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 3 := by native_decide |
| `BSD/LSeries5.lean:811` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 4 := by native_decide |
| `BSD/LSeries5.lean:820` | `native_decide` | have hz : aE5 5 = 0 := by native_decide |
| `BSD/LSeries5.lean:825` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 6 := by native_decide |
| `BSD/LSeries5.lean:835` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 7 := by native_decide |
| `BSD/LSeries5.lean:844` | `native_decide` | have hz : aE5 8 = 0 := by native_decide |
| `BSD/LSeries5.lean:849` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 9 := by native_decide |
| `BSD/LSeries5.lean:858` | `native_decide` | have hz : aE5 10 = 0 := by native_decide |
| `BSD/LSeries5.lean:863` | `native_decide` | have hz : aE5 11 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:874` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 12 := by native_decide |
| `BSD/LSeries5.lean:884` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 13 := by native_decide |
| `BSD/LSeries5.lean:894` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 14 := by native_decide |
| `BSD/LSeries5.lean:903` | `native_decide` | have hz : aE5 15 = 0 := by native_decide |
| `BSD/LSeries5.lean:908` | `native_decide` | have hz : aE5 16 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:918` | `native_decide` | have hz : aE5 17 = 0 := by native_decide |
| `BSD/LSeries5.lean:923` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 18 := by native_decide |
| `BSD/LSeries5.lean:932` | `native_decide` | have hz : aE5 19 = 0 := by native_decide |
| `BSD/LSeries5.lean:936` | `native_decide` | have hz : aE5 20 = 0 := by native_decide |
| `BSD/LSeries5.lean:941` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 21 := by native_decide |
| `BSD/LSeries5.lean:951` | `native_decide` | have hz : aE5 22 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:962` | `native_decide` | have hz : aE5 23 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:972` | `native_decide` | have hz : aE5 24 = 0 := by native_decide |
| `BSD/LSeries5.lean:976` | `native_decide` | have hz : aE5 25 = 0 := by native_decide |
| `BSD/LSeries5.lean:981` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 26 := by native_decide |
| `BSD/LSeries5.lean:991` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 27 := by native_decide |
| `BSD/LSeries5.lean:1001` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 28 := by native_decide |
| `BSD/LSeries5.lean:1011` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 29 := by native_decide |
| `BSD/LSeries5.lean:1020` | `native_decide` | have hz : aE5 30 = 0 := by native_decide |
| `BSD/LSeries5.lean:1025` | `native_decide` | have hz : aE5 31 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1036` | `native_decide` | have hz : aE5 32 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1047` | `native_decide` | have hz : aE5 33 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1057` | `native_decide` | have hz : aE5 34 = 0 := by native_decide |
| `BSD/LSeries5.lean:1061` | `native_decide` | have hz : aE5 35 = 0 := by native_decide |
| `BSD/LSeries5.lean:1066` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 36 := by native_decide |
| `BSD/LSeries5.lean:1076` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 37 := by native_decide |
| `BSD/LSeries5.lean:1085` | `native_decide` | have hz : aE5 38 = 0 := by native_decide |
| `BSD/LSeries5.lean:1090` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 39 := by native_decide |
| `BSD/LSeries5.lean:1099` | `native_decide` | have hz : aE5 40 = 0 := by native_decide |
| `BSD/LSeries5.lean:1104` | `native_decide` | have hz : aE5 41 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1115` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 42 := by native_decide |
| `BSD/LSeries5.lean:1125` | `native_decide` | have hz : aE5 43 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1136` | `native_decide` | have hz : aE5 44 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1146` | `native_decide` | have hz : aE5 45 = 0 := by native_decide |
| `BSD/LSeries5.lean:1151` | `native_decide` | have hz : aE5 46 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1162` | `native_decide` | have hz : (0 : ℤ) ≤ aE5 47 := by native_decide |
| `BSD/LSeries5.lean:1172` | `native_decide` | have hz : aE5 48 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1183` | `native_decide` | have hz : aE5 49 ≤ 0 := by native_decide |
| `BSD/LSeries5.lean:1193` | `native_decide` | have hz : aE5 50 = 0 := by native_decide |
| `BSD/LSeries5.lean:1202` | `native_decide` | native_decide |
| `BSD/LSeries5.lean:1207` | `native_decide` | native_decide |
| `BSD/LSeries5.lean:1212` | `native_decide` | native_decide |
| `BSD/LSeries5.lean:1217` | `native_decide` | native_decide |
| `BSD/LSeries5.lean:1222` | `native_decide` | native_decide |
| `BSD/LSeries5.lean:1362` | `native_decide` | have hq : ((1017 : ℚ) / 1250) ^ 51 < (1 : ℚ) / 10 ^ 4 := by native_decide |
| `BSD/LSeries5_43.lean:58` | `native_decide` | native_decide |
| `BSD/LSeries5_43.lean:236` | `native_decide` | · have h := (by native_decide : ∀ m ∈ Finset.range 801, \|(aE5_43 m : ℤ)\| ≤ 2 * m) |
| `BSD/LSeries5_43.lean:312` | `native_decide` | have heq : (1 : ℤ) = aE5_43 1 := by native_decide |
| `BSD/LSeries5_43.lean:327` | `native_decide` | have heq : (2 : ℤ) = aE5_43 2 := by native_decide |
| `BSD/LSeries5_43.lean:342` | `native_decide` | have heq : (2 : ℤ) = aE5_43 3 := by native_decide |
| `BSD/LSeries5_43.lean:357` | `native_decide` | have heq : (2 : ℤ) = aE5_43 4 := by native_decide |
| `BSD/LSeries5_43.lean:372` | `native_decide` | have hz : aE5_43 5 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:380` | `native_decide` | have heq : (4 : ℤ) = aE5_43 6 := by native_decide |
| `BSD/LSeries5_43.lean:395` | `native_decide` | have hz : aE5_43 7 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:403` | `native_decide` | have hz : aE5_43 8 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:411` | `native_decide` | have heq : (1 : ℤ) = aE5_43 9 := by native_decide |
| `BSD/LSeries5_43.lean:426` | `native_decide` | have hz : aE5_43 10 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:434` | `native_decide` | have heq : (3 : ℤ) = aE5_43 11 := by native_decide |
| `BSD/LSeries5_43.lean:449` | `native_decide` | have heq : (4 : ℤ) = aE5_43 12 := by native_decide |
| `BSD/LSeries5_43.lean:464` | `native_decide` | have heq : (5 : ℤ) = aE5_43 13 := by native_decide |
| `BSD/LSeries5_43.lean:479` | `native_decide` | have hz : aE5_43 14 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:487` | `native_decide` | have hz : aE5_43 15 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:495` | `native_decide` | have heq : (-4 : ℤ) = aE5_43 16 := by native_decide |
| `BSD/LSeries5_43.lean:510` | `native_decide` | have heq : (3 : ℤ) = aE5_43 17 := by native_decide |
| `BSD/LSeries5_43.lean:525` | `native_decide` | have heq : (2 : ℤ) = aE5_43 18 := by native_decide |
| `BSD/LSeries5_43.lean:540` | `native_decide` | have heq : (-2 : ℤ) = aE5_43 19 := by native_decide |
| `BSD/LSeries5_43.lean:555` | `native_decide` | have hz : aE5_43 20 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:563` | `native_decide` | have hz : aE5_43 21 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:571` | `native_decide` | have heq : (6 : ℤ) = aE5_43 22 := by native_decide |
| `BSD/LSeries5_43.lean:586` | `native_decide` | have heq : (1 : ℤ) = aE5_43 23 := by native_decide |
| `BSD/LSeries5_43.lean:601` | `native_decide` | have hz : aE5_43 24 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:609` | `native_decide` | have hz : aE5_43 25 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:617` | `native_decide` | have heq : (10 : ℤ) = aE5_43 26 := by native_decide |
| `BSD/LSeries5_43.lean:632` | `native_decide` | have heq : (-4 : ℤ) = aE5_43 27 := by native_decide |
| `BSD/LSeries5_43.lean:647` | `native_decide` | have hz : aE5_43 28 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:655` | `native_decide` | have heq : (-6 : ℤ) = aE5_43 29 := by native_decide |
| `BSD/LSeries5_43.lean:670` | `native_decide` | have hz : aE5_43 30 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:678` | `native_decide` | have heq : (-1 : ℤ) = aE5_43 31 := by native_decide |
| `BSD/LSeries5_43.lean:693` | `native_decide` | have heq : (-8 : ℤ) = aE5_43 32 := by native_decide |
| `BSD/LSeries5_43.lean:708` | `native_decide` | have heq : (6 : ℤ) = aE5_43 33 := by native_decide |
| `BSD/LSeries5_43.lean:723` | `native_decide` | have heq : (6 : ℤ) = aE5_43 34 := by native_decide |
| `BSD/LSeries5_43.lean:738` | `native_decide` | have hz : aE5_43 35 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:746` | `native_decide` | have heq : (2 : ℤ) = aE5_43 36 := by native_decide |
| `BSD/LSeries5_43.lean:761` | `native_decide` | have hz : aE5_43 37 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:769` | `native_decide` | have heq : (-4 : ℤ) = aE5_43 38 := by native_decide |
| `BSD/LSeries5_43.lean:784` | `native_decide` | have heq : (10 : ℤ) = aE5_43 39 := by native_decide |
| `BSD/LSeries5_43.lean:799` | `native_decide` | have hz : aE5_43 40 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:807` | `native_decide` | have heq : (5 : ℤ) = aE5_43 41 := by native_decide |
| `BSD/LSeries5_43.lean:822` | `native_decide` | have hz : aE5_43 42 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:830` | `native_decide` | have heq : (1 : ℤ) = aE5_43 43 := by native_decide |
| `BSD/LSeries5_43.lean:845` | `native_decide` | have heq : (6 : ℤ) = aE5_43 44 := by native_decide |
| `BSD/LSeries5_43.lean:860` | `native_decide` | have hz : aE5_43 45 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:868` | `native_decide` | have heq : (2 : ℤ) = aE5_43 46 := by native_decide |
| `BSD/LSeries5_43.lean:883` | `native_decide` | have heq : (-4 : ℤ) = aE5_43 47 := by native_decide |
| `BSD/LSeries5_43.lean:898` | `native_decide` | have heq : (-8 : ℤ) = aE5_43 48 := by native_decide |
| `BSD/LSeries5_43.lean:913` | `native_decide` | have heq : (-7 : ℤ) = aE5_43 49 := by native_decide |
| `BSD/LSeries5_43.lean:928` | `native_decide` | have hz : aE5_43 50 = 0 := by native_decide |
| `BSD/LSeries5_43.lean:995` | `native_decide` | native_decide |
| `BSD/LSeries5_43.lean:999` | `native_decide` | native_decide |
| `BSD/LSeries5_43.lean:1003` | `native_decide` | native_decide |
| `BSD/LSeries5_43.lean:1007` | `native_decide` | native_decide |
| `BSD/LSeries5_43.lean:1011` | `native_decide` | native_decide |
| `BSD/_check_tail.lean:19` | `native_decide` | have hq : ((1017 : ℚ) / 1250) ^ 51 < (1 : ℚ) / 10 ^ 4 := by native_decide |
| `BSD/_t43.lean:9` | `native_decide` | example : (0 : ℤ) ≤ aE5_43 1 := by native_decide |
| `BSD/_t43.lean:16` | `native_decide` | have hz : (0 : ℤ) ≤ aE5_43 1 := by native_decide |

## 退化证明（133）

> `sorry` / `admit`——命题没被证，只被跳过
>
> 另有 2445 条位于历史快照中，不计入本表，见附录 B。

| 位置 | 名称 | 内容 |
|---|---|---|
| `BSD/_check_split.lean:31` | `sorry` | sorry |
| `BSD/_check_split2.lean:30` | `sorry` | sorry |
| `BSD/_check_tsum.lean:29` | `sorry` | sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:137` | `sorry` | ⟨Ideal.span {γ.val}, by sorry⟩ |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:143` | `sorry` | sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:149` | `sorry` | sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:158` | `sorry` | sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:165` | `sorry` | <;> sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:189` | `sorry` | sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:194` | `sorry` | sorry |
| `OrderPreservingBijection/BijectionPhi/Basic.lean:201` | `sorry` | sorry |
| `OrderPreservingBijection/ContourIntegral.lean:1699` | `sorry` | CircleIntegrable (fun s => (primeDirichletSeries s - zetaLogDerivative s) * melinTransform f s) (1 / 2 : ℂ) contourRadiu |
| `OrderPreservingBijection/HeatKernel.lean:96` | `sorry` | manifoldIntegral (fun u => manifoldIntegral (fun z => f z u)) := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:157` | `sorry` | hyperbolicDistance (gammaAction n z) (gammaAction n w) = hyperbolicDistance z w := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:340` | `sorry` | Measurable (fun p : ManifoldM × ManifoldM => heatKernel t p.1 p.2) := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:346` | `sorry` | MeasureTheory.Integrable (fun w : ManifoldM => ‖heatKernel t z w‖ ^ 2) hyperbolicMeasure3 := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:354` | `sorry` | ∫ w : ManifoldM, ‖heatKernel t z w‖ ^ 2 ∂hyperbolicMeasure3) hyperbolicMeasure3 := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:364` | `sorry` | measurable := by sorry, |
| `OrderPreservingBijection/HeatKernel.lean:365` | `sorry` | sq_integrable := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:373` | `sorry` | contDiffOn := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:374` | `sorry` | lap_measurable := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:375` | `sorry` | lap_sq_integrable := by sorry |
| `OrderPreservingBijection/HeatKernel.lean:387` | `sorry` | heatOperator t (laplacian_M f) = laplacian_M (heatOperatorSmooth t f) := by sorry |
| `OrderPreservingBijection/HeatKernelConvolution.lean:32` | `sorry` | hyperbolicDistance z (sphericalPoint z w r θ) = r := by sorry |
| `OrderPreservingBijection/HeatKernelConvolution.lean:39` | `sorry` | ((Real.sinh r)^2 * Real.sin θ : ℂ) * f (sphericalPoint z w r θ) := by sorry |
| `OrderPreservingBijection/HeatKernelConvolution.lean:46` | `sorry` | Real.sinh r * Real.sinh (hyperbolicDistance z w) * Real.cos θ := by sorry |
| `OrderPreservingBijection/HeatKernelConvolution.lean:687` | `sorry` | heatKernel (t + s) z w := by sorry |
| `OrderPreservingBijection/HeatKernelConvolution.lean:698` | `sorry` | Real.rpow (4 * Real.pi * (t + s)) (-3 / 2 : ℝ) * Real.exp (-(t + s)) := by sorry |
| `OrderPreservingBijection/HeckeBridge.lean:126` | `sorry` | sorry |
| `OrderPreservingBijection/Interpolation.lean:55` | `sorry` | l0 ∉ S ∧ (Λ0 / 2 < l0 ∧ l0 < Λ0 ∨ Λ1 < l0)) := by sorry |
| `OrderPreservingBijection/Interpolation.lean:137` | `sorry` | contDiff2 := by sorry } |
| `OrderPreservingBijection/Interpolation.lean:269` | `sorry` | contDiff2 := by sorry } |
| `OrderPreservingBijection/Interpolation.lean:419` | `sorry` | ‖melinTransform h s‖ ≤ C * max B 1 / (1 + \|s.im\|) ^ 2) := by sorry |
| `OrderPreservingBijection/Interpolation.lean:453` | `sorry` | (∀ (s : ℂ), s ∈ T → melinTransform f.toTestFunction s = w s) := by sorry |
| `OrderPreservingBijection/Interpolation.lean:491` | `sorry` | (Complex.exp (s * (Real.log b : ℂ)) - Complex.exp (s * (Real.log a : ℂ))) / s := by sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:112` | `sorry` | sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:348` | `sorry` | = moebiusDenom (SL2C.mul g h) z t := by sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:361` | `sorry` | = moebiusNumZ (SL2C.mul g h) z t := by sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:491` | `sorry` | ∃ (n0 : ℕ), gammaEnum n0 = SL2C.one := by sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:507` | `sorry` | ∀ (n m : ℕ), ∃ (k : ℕ), gammaEnum k = SL2C.mul (gammaEnum n) (gammaEnum m) := by sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:548` | `sorry` | ∀ (n : ℕ), ∃ (m : ℕ), gammaEnum m = SL2C.inv (gammaEnum n) := by sorry |
| `OrderPreservingBijection/ManifoldInfrastructure.lean:611` | `sorry` | (∀ (p q : ManifoldM), p ∈ F → q ∈ F → p ≠ q → ¬ GammaEquiv p q) := by sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:18` | `sorry` | (MeasureTheory.volume.restrict (Set.Ioi (0 : ℝ))) := by sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:226` | `sorry` | intro x hx; sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:234` | `sorry` | have h_left_zero : ∀ x ∈ Set.Ioc (0:ℝ) a, A x + s * B x = 0 := by sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:235` | `sorry` | have h_right_zero : ∀ x ∈ Set.Ioi b, A x + s * B x = 0 := by sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:238` | `sorry` | sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:247` | `sorry` | sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:265` | `sorry` | sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:274` | `sorry` | sorry |
| `OrderPreservingBijection/MellinInfrastructure.lean:278` | `sorry` | sorry |
| `OrderPreservingBijection/ZetaZeros.lean:91` | `sorry` | sorry |
| `OrderPreservingBijection/stage_3.lean:1274` | `sorry` | sorry |
| `OrderPreservingBijection/stage_3.lean:1288` | `sorry` | sorry |
| `OrderPreservingBijection/stage_3.lean:1366` | `sorry` | sorry |
| `OrderPreservingBijection/stage_3.lean:1428` | `sorry` | sorry |
| `OrderPreservingBijection/stage_3.lean:1441` | `sorry` | have h_placeholder : dedekindZetaReal s = 1 := by sorry |
| `OrderPreservingBijection/stage_4.lean:83` | `sorry` | theorem cocompactQuotientHypothesis : CocompactQuotientHypothesis := by sorry |
| `OrderPreservingBijection/stage_4.lean:149` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:159` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:307` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:314` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:468` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:512` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:649` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:871` | `sorry` | Measurable (fun w : ManifoldX => shimuraKernel z w) := by sorry |
| `OrderPreservingBijection/stage_4.lean:876` | `sorry` | MeasureTheory.Integrable (fun w : ManifoldX => ‖shimuraKernel z w‖ ^ 2) hyperbolicMeasure2 := by sorry |
| `OrderPreservingBijection/stage_4.lean:882` | `sorry` | Measurable (fun p : ManifoldM × ManifoldX => shimuraKernel p.1 p.2) := by sorry |
| `OrderPreservingBijection/stage_4.lean:893` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4.lean:899` | `sorry` | measurable := by sorry, |
| `OrderPreservingBijection/stage_4.lean:900` | `sorry` | sq_integrable := by sorry |
| `OrderPreservingBijection/stage_4.lean:909` | `sorry` | contDiffOn := by sorry |
| `OrderPreservingBijection/stage_4.lean:910` | `sorry` | lap_measurable := by sorry |
| `OrderPreservingBijection/stage_4.lean:911` | `sorry` | lap_sq_integrable := by sorry |
| `OrderPreservingBijection/stage_4.lean:975` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1307` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1334` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1345` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1491` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1621` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1631` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:1636` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:2111` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:2130` | `admit` | admit |
| `OrderPreservingBijection/stage_4.lean:3804` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4.lean:3829` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4.lean:3851` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4.lean:5863` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:76` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:209` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:345` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:482` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:747` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:769` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:997` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1025` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1036` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1182` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1246` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1313` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1499` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:1820` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:2575` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:2589` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:2612` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:2714` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:3005` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:3095` | `sorry` | sorry |
| `OrderPreservingBijection/stage_4_m.lean:3168` | `sorry` | sorry |
| `OrderPreservingBijection/test_bounded_discrete.lean:27` | `sorry` | sorry |
| `OrderPreservingBijection/test_bounded_discrete3.lean:27` | `sorry` | sorry |
| `OrderPreservingBijection/test_g_convex.lean:21` | `sorry` | sorry |
| `OrderPreservingBijection/test_g_convex.lean:30` | `sorry` | sorry |
| `OrderPreservingBijection/test_general_rpow_ineq.lean:72` | `sorry` | sorry |
| `OrderPreservingBijection/test_integral_rpow.lean:82` | `sorry` | sorry |
| `OrderPreservingBijection/test_mellin_integral_bound.lean:56` | `sorry` | sorry |
| `OrderPreservingBijection/test_mellin_integral_bound.lean:356` | `sorry` | sorry |
| `OrderPreservingBijection/test_poly_roots.lean:12` | `sorry` | sorry |
| `_probe/Probe_norm.lean:22` | `sorry` | have hpoint : \|f x - g x\| ≤ f x * (1 - g x) := by sorry |
| `mellin_eq_block.lean:20` | `admit` | admit |
| `proof_block.lean:7` | `admit` | have h_mellin_eq : melinTransform h.toTestFunction s = (1:ℂ)/(s*(s+1)) * ∫ x in Set.Icc ε₀ R₀, f x := by admit |
| `proof_block.lean:8` | `admit` | have h_int : MeasureTheory.IntegrableOn f (Set.Icc ε₀ R₀) := by admit |
| `proof_body.lean:9` | `admit` | have h_int : MeasureTheory.IntegrableOn f (Set.Icc ε₀ R₀) := by admit |
| `proof_body.lean:10` | `admit` | have h_mellin_eq : melinTransform h.toTestFunction s = (1:ℂ)/(s*(s+1)) * ∫ x in Set.Icc ε₀ R₀, f x := by admit |
| `proof_body.lean:35` | `admit` | 8 * B' * (R₀ ^ 3 + 1) / \|s.im\| ^ 2 := by admit |
| `test_full_summable.lean:78` | `sorry` | sorry |
| `test_full_summable.lean:89` | `sorry` | sorry |
| `test_full_summable.lean:101` | `sorry` | sorry |
| `test_full_summable.lean:102` | `sorry` | · sorry |
| `test_full_summable2.lean:134` | `sorry` | sorry |
| `test_small_fin.lean:16` | `sorry` | sorry |
| `test_small_fin.lean:17` | `sorry` | sorry |
| `track_sorry.lean:29` | `admit` | n == `admit \|\| |

## 退化定义（6）

> `:= 0 / True / trivial …` 常量冒充结构（启发式，需 elaboration 确认）
>
> 另有 118 条位于历史快照中，不计入本表，见附录 B。

| 位置 | 名称 | 内容 | 作者注释 |
|---|---|---|---|
| `BSD/GrHChain389.lean:128` | `prodC389` | prodC389 : ℝ := 1 | ∏c_p = 1（389 半稳定：c₃₈₉ = 1，其余无）。 |
| `OrderPreservingBijection/ContourIntegral.lean:33` | `contourRadius` | contourRadius : ℝ := 1 | 围道半径（def）：Weil 显式公式中使用的圆围道半径。 以 1/2 为中心。具体值不影响结论（围道积分形变不变性），取 1 简化。 从 opaque 降为 def：任意正实数均可，取 1 是规范选择。 |
| `OrderPreservingBijection/LaplacianBeltramiX.lean:35` | `exC` | exC : ℂ := 1 | 坐标基：x 轴（`1`）。 |
| `OrderPreservingBijection/stage_4.lean:633` | `parabolicTerm` | parabolicTerm (f : TestFunction) : ℂ := 0 | 抛物（幂幺）共轭类贡献（def，恒为零）： P(f) = 0。 对 Q-rank 0 的算术群（如 PSL₂(O_K) for Q(√5)）， 没有非平凡幂幺共轭类的连续贡献。 |
| `OrderPreservingBijection/stage_4_m.lean:466` | `parabolicTerm` | parabolicTerm (f : TestFunction) : ℂ := 0 | 抛物（幂幺）共轭类贡献（def，恒为零）： P(f) = 0。 对 Q-rank 0 的算术群（如 PSL₂(O_K) for Q(√5)）， 没有非平凡幂幺共轭类的连续贡献。 |
| `QRH/S7_1_Main.lean:70` | `WeakRealPart` | WeakRealPart (_T : ℝ) (_Z : ZeroSet) : Prop := True | 弱实部假设（BGS 同款）：对 T^{3/8}<γ≤T 的零点，\|β−1/2\| ≤ 1/(2 log T)。 |

## 附录 B — 历史快照（不计入欠账）

按文件计数。这些是过去的整树副本与同名变体，逐行列出只会让同一行源文本出现三次；给出文件名和条数，足够回答「这个旧副本里有什么」，也足够把它们加回头条。

| 文件 | 手写假设 | 编译期计算 | 退化证明 | 退化定义 | 合计 |
|---|---|---|---|---|---|
| `A5CharQ5/2026-11-02/CharValues.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-02/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-02/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-02/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-02/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-02/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-02/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-04/CharValues.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-04/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-04/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-04/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-04/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-04/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-04/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-16/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-16/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-16/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-11-16/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-16/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-16/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-16/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-11-16/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-16/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-16/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-16/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-16/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-16/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-22/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-22/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-22/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-11-22/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-22/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-22/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-22/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-11-22/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-22/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-22/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-22/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-22/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-22/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-23/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-23/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-23/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-11-23/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-23/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-23/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-23/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-11-23/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-23/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-23/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-23/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-23/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-23/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-25/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-25/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-25/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-11-25/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-25/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-25/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-25/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-11-25/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-25/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-25/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-25/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-25/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-25/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-27/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-11-27/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-27/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-11-27/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-27/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-27/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-11-27/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-11-27/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-11-27/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-11-27/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-11-27/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-11-27/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-11-27/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-01/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-01/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-01/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-01/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-01/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-01/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-01/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-01/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-01/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-01/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-01/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-01/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-01/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-03/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-03/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-03/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-03/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-03/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-03/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-03/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-03/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-03/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-03/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-03/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-03/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-03/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-04/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-04/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-04/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-04/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-04/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-04/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-04/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-04/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-04/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-04/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-04/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-04/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-04/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-05/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-05/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-05/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-05/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-05/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-05/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-05/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-05/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-05/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-05/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-05/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-05/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-05/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-07/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-07/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-07/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-07/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-07/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-07/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-07/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-07/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-07/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-07/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-07/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-07/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-07/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-11/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-11/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-11/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-11/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-11/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-11/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-11/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-11/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-11/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-11/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-11/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-11/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-11/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-14/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-14/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-14/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-14/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-14/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-14/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-14/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-14/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-14/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-14/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-14/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-14/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-14/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-15/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-15/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-15/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-15/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-15/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-15/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-15/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-15/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-15/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-15/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-15/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-15/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-15/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-19/ConjClasses.lean` | 0 | 5 | 0 | 0 | 5 |
| `A5CharQ5/2026-12-19/ProbeCare.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-19/ProbeConj.lean` | 0 | 4 | 0 | 0 | 4 |
| `A5CharQ5/2026-12-19/ProbeFive3.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-19/ProbeSeg.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-19/ProbeTwoTwo.lean` | 0 | 1 | 0 | 0 | 1 |
| `A5CharQ5/2026-12-19/ProbeTwoTwoCount.lean` | 0 | 2 | 0 | 0 | 2 |
| `A5CharQ5/2026-12-19/TestNth2.lean` | 0 | 0 | 1 | 0 | 1 |
| `A5CharQ5/2026-12-19/TestNth3.lean` | 0 | 0 | 3 | 0 | 3 |
| `A5CharQ5/2026-12-19/TestNth4.lean` | 0 | 0 | 5 | 0 | 5 |
| `A5CharQ5/2026-12-19/TestNth7.lean` | 0 | 0 | 4 | 0 | 4 |
| `A5CharQ5/2026-12-19/TestNth9.lean` | 0 | 0 | 2 | 0 | 2 |
| `A5CharQ5/2026-12-19/probe_native_decide.lean` | 0 | 5 | 0 | 0 | 5 |
| `BSD/20261007_2a_group_law/Main.lean` | 7 | 0 | 0 | 0 | 7 |
| `BSD/20261008_pstar3_strict/Main.lean` | 7 | 0 | 0 | 0 | 7 |
| `BSD/20261008_pstar3_strict/Positivity.lean` | 78 | 0 | 0 | 0 | 78 |
| `BSD/20261010_grh_retire/Main.lean` | 7 | 0 | 0 | 0 | 7 |
| `BSD/20261010_grh_retire/PStarOr.lean` | 3 | 0 | 0 | 0 | 3 |
| `BSD/20261010_grh_retire/Positivity.lean` | 78 | 0 | 0 | 0 | 78 |
| `BSD/20261010_grh_retire/PositivityGRH.lean` | 18 | 0 | 0 | 0 | 18 |
| `OrderPreservingBijection/stage_4_before_contour_shift.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_dolgopyat.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_downgrade.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h821.lean` | 10 | 0 | 25 | 1 | 36 |
| `OrderPreservingBijection/stage_4_before_h821_v2.lean` | 10 | 0 | 24 | 1 | 35 |
| `OrderPreservingBijection/stage_4_before_h821_v4.lean` | 10 | 0 | 24 | 1 | 35 |
| `OrderPreservingBijection/stage_4_before_h821_v5.lean` | 10 | 0 | 24 | 1 | 35 |
| `OrderPreservingBijection/stage_4_before_h822_v2.lean` | 10 | 0 | 25 | 1 | 36 |
| `OrderPreservingBijection/stage_4_before_h83.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v10.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v11.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v12.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v13.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v2.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v3.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v4.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v5.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v6.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v7.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v8.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h83_v9.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h91.lean` | 10 | 0 | 22 | 1 | 33 |
| `OrderPreservingBijection/stage_4_before_h91_step3.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_h91_v2.lean` | 10 | 0 | 22 | 1 | 33 |
| `OrderPreservingBijection/stage_4_before_h91_v3.lean` | 10 | 0 | 22 | 1 | 33 |
| `OrderPreservingBijection/stage_4_before_h91_v4.lean` | 10 | 0 | 22 | 1 | 33 |
| `OrderPreservingBijection/stage_4_before_h92.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_downgrade.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_v2.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_v3.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_v4.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_v5.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_v6.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h92_v7.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h_dirichlet_eq.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h_main2.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_h_mellin_inversion.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_jlSpectrumMap_finite_fibers.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_jl_sorries.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_last_5.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_nontrivial_zero.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_perron.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_perron2.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_perron3.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_perron4.lean` | 10 | 0 | 23 | 1 | 34 |
| `OrderPreservingBijection/stage_4_before_perron5.lean` | 10 | 0 | 25 | 1 | 36 |
| `OrderPreservingBijection/stage_4_before_triangle_ineq.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_zero_counting.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/stage_4_before_zero_weighted.lean` | 10 | 0 | 21 | 1 | 32 |
| `OrderPreservingBijection/test_integral_rpow_before_fix.lean` | 0 | 0 | 1 | 0 | 1 |
| `OrderPreservingBijection/test_integral_rpow_before_fix_v3.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-11-27/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-11-27/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-11-27/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-01/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-01/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-01/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-03/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-03/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-03/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-04/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-04/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-04/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-05/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-05/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-05/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-07/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-07/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-07/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-11/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-11/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-11/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-14/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-14/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-14/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-15/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-15/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-15/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `QRH/2026-12-19/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `QRH/2026-12-19/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `QRH/2026-12-19/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-10-27/S7_1_Core.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-10-27/S7_1_Main.lean` | 19 | 0 | 0 | 1 | 20 |
| `archive/snapshots/qrh/2026-10-27/S7_1_Stage3.lean` | 8 | 0 | 0 | 0 | 8 |
| `archive/snapshots/qrh/2026-10-29/S7_1_Core.lean` | 2 | 0 | 0 | 0 | 2 |
| `archive/snapshots/qrh/2026-10-29/S7_1_Main.lean` | 16 | 0 | 0 | 1 | 17 |
| `archive/snapshots/qrh/2026-10-29/S7_1_Stage3.lean` | 7 | 0 | 0 | 0 | 7 |
| `archive/snapshots/qrh/2026-10-30/S7_1_Core.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-10-30/S7_1_Main.lean` | 16 | 0 | 0 | 1 | 17 |
| `archive/snapshots/qrh/2026-10-30/S7_1_Stage3.lean` | 6 | 0 | 0 | 0 | 6 |
| `archive/snapshots/qrh/2026-11-01/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-01/S7_1_Core.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-01/S7_1_Main.lean` | 16 | 0 | 0 | 1 | 17 |
| `archive/snapshots/qrh/2026-11-01/S7_1_Stage3.lean` | 6 | 0 | 0 | 0 | 6 |
| `archive/snapshots/qrh/2026-11-02/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-02/S7_1_Core.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-02/S7_1_Main.lean` | 16 | 0 | 0 | 1 | 17 |
| `archive/snapshots/qrh/2026-11-02/S7_1_Stage3.lean` | 6 | 0 | 0 | 0 | 6 |
| `archive/snapshots/qrh/2026-11-04/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-04/S7_1_Core.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-04/S7_1_Main.lean` | 16 | 0 | 0 | 1 | 17 |
| `archive/snapshots/qrh/2026-11-04/S7_1_Stage3.lean` | 6 | 0 | 0 | 0 | 6 |
| `archive/snapshots/qrh/2026-11-22/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-22/S7_1_Core.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-22/S7_1_Main.lean` | 16 | 0 | 0 | 1 | 17 |
| `archive/snapshots/qrh/2026-11-22/S7_1_Stage3.lean` | 6 | 0 | 0 | 0 | 6 |
| `archive/snapshots/qrh/2026-11-23/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-23/S7_1_Main.lean` | 8 | 0 | 0 | 1 | 9 |
| `archive/snapshots/qrh/2026-11-23/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-25/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/2026-11-25/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `archive/snapshots/qrh/2026-11-25/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/snapshots/qrh/latest/Probe_norm.lean` | 0 | 0 | 1 | 0 | 1 |
| `archive/snapshots/qrh/latest/S7_1_Main.lean` | 7 | 0 | 0 | 1 | 8 |
| `archive/snapshots/qrh/latest/S7_1_Stage3.lean` | 1 | 0 | 0 | 0 | 1 |
| `archive/stage_4_before_contour_shift.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_dolgopyat.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_downgrade.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h821.lean` | 10 | 0 | 25 | 1 | 36 |
| `archive/stage_4_before_h821_v2.lean` | 10 | 0 | 24 | 1 | 35 |
| `archive/stage_4_before_h821_v4.lean` | 10 | 0 | 24 | 1 | 35 |
| `archive/stage_4_before_h821_v5.lean` | 10 | 0 | 24 | 1 | 35 |
| `archive/stage_4_before_h822_v2.lean` | 10 | 0 | 25 | 1 | 36 |
| `archive/stage_4_before_h83.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v10.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v11.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v12.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v13.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v2.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v3.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v4.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v5.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v6.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v7.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v8.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h83_v9.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h91.lean` | 10 | 0 | 22 | 1 | 33 |
| `archive/stage_4_before_h91_step3.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_h91_v2.lean` | 10 | 0 | 22 | 1 | 33 |
| `archive/stage_4_before_h91_v3.lean` | 10 | 0 | 22 | 1 | 33 |
| `archive/stage_4_before_h91_v4.lean` | 10 | 0 | 22 | 1 | 33 |
| `archive/stage_4_before_h92.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_downgrade.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_v2.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_v3.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_v4.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_v5.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_v6.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h92_v7.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h_dirichlet_eq.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h_main2.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_h_mellin_inversion.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_jlSpectrumMap_finite_fibers.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_jl_sorries.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_last_5.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_nontrivial_zero.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_perron.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_perron2.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_perron3.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_perron4.lean` | 10 | 0 | 23 | 1 | 34 |
| `archive/stage_4_before_perron5.lean` | 10 | 0 | 25 | 1 | 36 |
| `archive/stage_4_before_triangle_ineq.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_zero_counting.lean` | 10 | 0 | 21 | 1 | 32 |
| `archive/stage_4_before_zero_weighted.lean` | 10 | 0 | 21 | 1 | 32 |

## 附录 A — 参与扫描的文件（sha256）

表里的每个位置都可以按这列哈希核回源码；`清单 sha256` 是这些行拼接后的哈希，一个数字钉住整份快照。

| 文件 | 行数 | sha256 |
|---|---|---|
| `A5CharQ5/2026-11-02/A5CharQ5.lean` | 3 | `0e671386f7e9abed` |
| `A5CharQ5/2026-11-02/A5Defs.lean` | 1570 | `96d8db570fdb9232` |
| `A5CharQ5/2026-11-02/CharValues.lean` | 43 | `1b14406df1bd6496` |
| `A5CharQ5/2026-11-02/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-02/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-02/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-02/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-02/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-02/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-02/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-02/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-02/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-02/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-02/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-02/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-02/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-02/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-11-04/A5CharQ5.lean` | 3 | `0e671386f7e9abed` |
| `A5CharQ5/2026-11-04/A5Defs.lean` | 1786 | `1ad0e94a0c4756cd` |
| `A5CharQ5/2026-11-04/CharValues.lean` | 43 | `1b14406df1bd6496` |
| `A5CharQ5/2026-11-04/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-04/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-11-04/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-04/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-04/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-04/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-04/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-04/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-04/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-04/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-04/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-04/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-04/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-04/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-04/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-11-16/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-11-16/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-11-16/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-11-16/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-11-16/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-11-16/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-11-16/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-11-16/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-11-16/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-11-16/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-11-16/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-11-16/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-11-16/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-11-16/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-11-16/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-11-16/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-11-16/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-11-16/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-11-16/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-11-16/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-11-16/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-11-16/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-11-16/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-11-16/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-16/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-11-16/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-16/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-16/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-16/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-16/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-16/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-16/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-16/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-16/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-16/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-16/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-16/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-16/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-11-22/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-11-22/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-11-22/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-11-22/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-11-22/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-11-22/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-11-22/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-11-22/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-11-22/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-11-22/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-11-22/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-11-22/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-11-22/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-11-22/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-11-22/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-11-22/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-11-22/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-11-22/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-11-22/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-11-22/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-11-22/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-11-22/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-11-22/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-11-22/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-22/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-11-22/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-22/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-22/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-22/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-22/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-22/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-22/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-22/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-22/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-22/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-22/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-22/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-22/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-11-23/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-11-23/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-11-23/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-11-23/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-11-23/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-11-23/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-11-23/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-11-23/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-11-23/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-11-23/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-11-23/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-11-23/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-11-23/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-11-23/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-11-23/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-11-23/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-11-23/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-11-23/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-11-23/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-11-23/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-11-23/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-11-23/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-11-23/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-11-23/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-23/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-11-23/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-23/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-23/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-23/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-23/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-23/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-23/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-23/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-23/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-23/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-23/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-23/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-23/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-11-25/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-11-25/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-11-25/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-11-25/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-11-25/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-11-25/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-11-25/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-11-25/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-11-25/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-11-25/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-11-25/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-11-25/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-11-25/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-11-25/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-11-25/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-11-25/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-11-25/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-11-25/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-11-25/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-11-25/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-11-25/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-11-25/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-11-25/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-11-25/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-25/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-11-25/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-25/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-25/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-25/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-25/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-25/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-25/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-25/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-25/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-25/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-25/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-25/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-25/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-11-27/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-11-27/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-11-27/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-11-27/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-11-27/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-11-27/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-11-27/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-11-27/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-11-27/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-11-27/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-11-27/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-11-27/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-11-27/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-11-27/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-11-27/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-11-27/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-11-27/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-11-27/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-11-27/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-11-27/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-11-27/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-11-27/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-11-27/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-11-27/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-11-27/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-11-27/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-11-27/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-11-27/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-11-27/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-11-27/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-11-27/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-11-27/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-11-27/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-11-27/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-11-27/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-11-27/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-11-27/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-11-27/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-01/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-01/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-01/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-01/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-01/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-01/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-01/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-01/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-01/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-01/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-01/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-01/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-01/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-01/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-01/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-01/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-01/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-01/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-01/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-01/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-01/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-01/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-01/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-01/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-01/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-01/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-01/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-01/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-01/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-01/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-01/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-01/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-01/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-01/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-01/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-01/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-01/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-01/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-03/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-03/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-03/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-03/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-03/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-03/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-03/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-03/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-03/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-03/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-03/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-03/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-03/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-03/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-03/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-03/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-03/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-03/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-03/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-03/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-03/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-03/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-03/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-03/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-03/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-03/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-03/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-03/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-03/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-03/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-03/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-03/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-03/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-03/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-03/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-03/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-03/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-03/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-04/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-04/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-04/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-04/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-04/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-04/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-04/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-04/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-04/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-04/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-04/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-04/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-04/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-04/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-04/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-04/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-04/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-04/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-04/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-04/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-04/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-04/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-04/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-04/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-04/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-04/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-04/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-04/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-04/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-04/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-04/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-04/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-04/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-04/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-04/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-04/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-04/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-04/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-05/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-05/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-05/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-05/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-05/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-05/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-05/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-05/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-05/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-05/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-05/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-05/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-05/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-05/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-05/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-05/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-05/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-05/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-05/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-05/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-05/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-05/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-05/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-05/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-05/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-05/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-05/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-05/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-05/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-05/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-05/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-05/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-05/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-05/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-05/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-05/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-05/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-05/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-07/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-07/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-07/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-07/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-07/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-07/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-07/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-07/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-07/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-07/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-07/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-07/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-07/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-07/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-07/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-07/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-07/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-07/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-07/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-07/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-07/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-07/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-07/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-07/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-07/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-07/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-07/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-07/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-07/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-07/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-07/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-07/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-07/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-07/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-07/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-07/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-07/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-07/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-11/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-11/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-11/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-11/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-11/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-11/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-11/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-11/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-11/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-11/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-11/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-11/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-11/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-11/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-11/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-11/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-11/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-11/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-11/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-11/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-11/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-11/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-11/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-11/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-11/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-11/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-11/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-11/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-11/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-11/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-11/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-11/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-11/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-11/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-11/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-11/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-11/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-11/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-14/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-14/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-14/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-14/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-14/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-14/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-14/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-14/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-14/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-14/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-14/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-14/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-14/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-14/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-14/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-14/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-14/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-14/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-14/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-14/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-14/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-14/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-14/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-14/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-14/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-14/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-14/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-14/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-14/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-14/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-14/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-14/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-14/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-14/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-14/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-14/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-14/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-14/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-15/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-15/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-15/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-15/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-15/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-15/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-15/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-15/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-15/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-15/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-15/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-15/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-15/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-15/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-15/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-15/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-15/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-15/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-15/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-15/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-15/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-15/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-15/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-15/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-15/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-15/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-15/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-15/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-15/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-15/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-15/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-15/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-15/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-15/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-15/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-15/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-15/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-15/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `A5CharQ5/2026-12-19/A5CharQ5.lean` | 4 | `225248539af6903f` |
| `A5CharQ5/2026-12-19/A5Defs.lean` | 1890 | `16f0d19882294802` |
| `A5CharQ5/2026-12-19/CharValues.lean` | 68 | `05bf266f1abcb271` |
| `A5CharQ5/2026-12-19/ConjClasses.lean` | 998 | `8e879aa7f60d7977` |
| `A5CharQ5/2026-12-19/ProbeCare.lean` | 29 | `51f2460a60f81824` |
| `A5CharQ5/2026-12-19/ProbeCent.lean` | 64 | `660af129933e18e5` |
| `A5CharQ5/2026-12-19/ProbeCharBridge.lean` | 65 | `e67f570cde3a5534` |
| `A5CharQ5/2026-12-19/ProbeCharInv.lean` | 50 | `d82eabe202840943` |
| `A5CharQ5/2026-12-19/ProbeConj.lean` | 26 | `17fc926b6cb826b6` |
| `A5CharQ5/2026-12-19/ProbeCycle.lean` | 82 | `a572c029c24d9354` |
| `A5CharQ5/2026-12-19/ProbeFinal.lean` | 113 | `242550ea989fb521` |
| `A5CharQ5/2026-12-19/ProbeFive.lean` | 27 | `250d40cb0c549440` |
| `A5CharQ5/2026-12-19/ProbeFive2.lean` | 64 | `ac1c0ee7eec0551e` |
| `A5CharQ5/2026-12-19/ProbeFive3.lean` | 123 | `01876533d4321fde` |
| `A5CharQ5/2026-12-19/ProbeKer.lean` | 31 | `23de6f0c05decb12` |
| `A5CharQ5/2026-12-19/ProbeSeg.lean` | 197 | `d786fb08ce5173a8` |
| `A5CharQ5/2026-12-19/ProbeSum.lean` | 54 | `040be881f5786f14` |
| `A5CharQ5/2026-12-19/ProbeSwap.lean` | 26 | `013288f92bdff18c` |
| `A5CharQ5/2026-12-19/ProbeThree.lean` | 14 | `f8f9896e331a3b4d` |
| `A5CharQ5/2026-12-19/ProbeThreeCount.lean` | 53 | `056f6b057a15b063` |
| `A5CharQ5/2026-12-19/ProbeToLin.lean` | 17 | `a7532ce505628620` |
| `A5CharQ5/2026-12-19/ProbeTwoTwo.lean` | 109 | `61e421b619b794e5` |
| `A5CharQ5/2026-12-19/ProbeTwoTwoCount.lean` | 57 | `e303d6e20fd37cef` |
| `A5CharQ5/2026-12-19/TestNth.lean` | 20 | `0550d4b00ae2e783` |
| `A5CharQ5/2026-12-19/TestNth10.lean` | 104 | `ebaeb8a2fa305340` |
| `A5CharQ5/2026-12-19/TestNth2.lean` | 146 | `9ed4f84244152ee5` |
| `A5CharQ5/2026-12-19/TestNth3.lean` | 139 | `2a37c7c9fa4d1854` |
| `A5CharQ5/2026-12-19/TestNth4.lean` | 75 | `da07a4aa2a19136e` |
| `A5CharQ5/2026-12-19/TestNth5.lean` | 55 | `d4dcea1018d5a50f` |
| `A5CharQ5/2026-12-19/TestNth6.lean` | 55 | `ff0a42d7b51b81a5` |
| `A5CharQ5/2026-12-19/TestNth7.lean` | 75 | `8a58abc49fca282b` |
| `A5CharQ5/2026-12-19/TestNth8.lean` | 94 | `340059468a6c551a` |
| `A5CharQ5/2026-12-19/TestNth9.lean` | 89 | `81ce069a5a2ad5bc` |
| `A5CharQ5/2026-12-19/probe3.lean` | 93 | `9e89d3f3c29138e3` |
| `A5CharQ5/2026-12-19/probe4.lean` | 29 | `c8dbf3633d5ab683` |
| `A5CharQ5/2026-12-19/probe_api.lean` | 16 | `1b22740fc8a8a67f` |
| `A5CharQ5/2026-12-19/probe_group.lean` | 30 | `fd2647e23b8234bf` |
| `A5CharQ5/2026-12-19/probe_native_decide.lean` | 20 | `48d498993720ede6` |
| `BSD.lean` | 23 | `b20fc09daab532c0` |
| `BSD/20261007_2a_group_law/Main.lean` | 191 | `689c23f898d9a5bc` |
| `BSD/20261007_2a_group_law/TwoDescent.lean` | 338 | `9d87f6db57e86707` |
| `BSD/20261007_2a_group_law/_check_2a.lean` | 97 | `c8357a5ae41352fa` |
| `BSD/20261007_2a_group_law/_check_2a_ax.lean` | 11 | `f06f60cd192a81e6` |
| `BSD/20261007_2a_group_law/_check_2b.lean` | 95 | `0611c07aa05af42c` |
| `BSD/20261007_2a_group_law/_check_2b_ax.lean` | 10 | `3667e8975f4d41e8` |
| `BSD/20261008_pstar3_strict/Main.lean` | 216 | `1e4b4905183330df` |
| `BSD/20261008_pstar3_strict/Positivity.lean` | 734 | `51db81081039badc` |
| `BSD/20261008_pstar3_strict/_check_positivity.lean` | 45 | `b7495c549e8a492a` |
| `BSD/20261010_grh_retire/Main.lean` | 251 | `23eb0ce80feb6811` |
| `BSD/20261010_grh_retire/PStarOr.lean` | 111 | `3af695c86c5c89eb` |
| `BSD/20261010_grh_retire/Positivity.lean` | 734 | `51db81081039badc` |
| `BSD/20261010_grh_retire/PositivityGRH.lean` | 538 | `bd4191bbcfec917e` |
| `BSD/20261010_grh_retire/_check_p_star_or.lean` | 12 | `4faa8ea845491ef4` |
| `BSD/20261010_grh_retire/_check_positivity_grh.lean` | 22 | `ccb0a99dc22e0eb7` |
| `BSD/AddSubSym2.lean` | 233 | `03644bc3d6f356cc` |
| `BSD/BSD.lean` | 7 | `a213434a23965890` |
| `BSD/Bidegree11.lean` | 384 | `b4d2caa555bd7e8a` |
| `BSD/ChebyshevBound.lean` | 224 | `901bf223c4fc7636` |
| `BSD/CoefMult.lean` | 189 | `ae2b0ac0300a586a` |
| `BSD/CoefMult389.lean` | 104 | `76dba2457476b2d7` |
| `BSD/CoefMult389Sharp.lean` | 75 | `3ee1023136206aba` |
| `BSD/CoefMultLinear.lean` | 184 | `04523f5816140343` |
| `BSD/CoefMultLinearTail.lean` | 200 | `31f483603e84d99c` |
| `BSD/CoefMultSharp.lean` | 116 | `9926164ba9dec87d` |
| `BSD/Count37a1.lean` | 45 | `5c824c23ffeb6514` |
| `BSD/DescentAssembly.lean` | 150 | `2c8d02b7211cbb2b` |
| `BSD/DescentBound.lean` | 117 | `c63512e4e9c85fa3` |
| `BSD/DescentGroup.lean` | 126 | `32d275dc0aef9b00` |
| `BSD/EulerSystem.lean` | 191 | `0bfd4df1a5a5a286` |
| `BSD/ExclusionReduction.lean` | 196 | `82883196a1288886` |
| `BSD/Foundation.lean` | 153 | `09b333e8850f4046` |
| `BSD/GrHChain389.lean` | 339 | `1b25f3834dc18f62` |
| `BSD/Height.lean` | 132 | `77b94a57ab01101a` |
| `BSD/HeightDescent.lean` | 195 | `daa04c0bd2f311f4` |
| `BSD/HeightDup.lean` | 414 | `c7d8735b7d77faac` |
| `BSD/HeightNorthcott.lean` | 143 | `a42f6362b0f1088a` |
| `BSD/HeightRootBound.lean` | 221 | `766fe3b3859ba74f` |
| `BSD/LPrime.lean` | 1559 | `f660df5ddca79a2c` |
| `BSD/LPrime43.lean` | 764 | `675733203175b7a1` |
| `BSD/LSeries389.lean` | 153 | `bbc41e30e3574bd9` |
| `BSD/LSeries389Deriv.lean` | 710 | `aa84ec57663a53a3` |
| `BSD/LSeries389Gen.lean` | 213 | `f4feb044bb71a494` |
| `BSD/LSeries5.lean` | 1531 | `e7dd3a966595af81` |
| `BSD/LSeries5_43.lean` | 1249 | `3bf20c686c759484` |
| `BSD/LeibnizReduction.lean` | 361 | `35fb61deb1d5aa47` |
| `BSD/LeibnizThird.lean` | 209 | `82a079244de15c63` |
| `BSD/MWFinite.lean` | 85 | `cde39e22f82842f1` |
| `BSD/MWRankBridge.lean` | 63 | `de36e59539591ea9` |
| `BSD/Main.lean` | 345 | `3366a814e717a64e` |
| `BSD/MellinTail.lean` | 175 | `627e8980ad28175c` |
| `BSD/MordellWeil.lean` | 184 | `783c9f0f5ed1e8b3` |
| `BSD/Numeric.lean` | 135 | `ddc8545f64f63c8d` |
| `BSD/PStarOr/PStarOr.lean` | 111 | `3af695c86c5c89eb` |
| `BSD/PStarOr/_check_p_star_or.lean` | 12 | `4faa8ea845491ef4` |
| `BSD/ParaAlg.lean` | 143 | `0be4cec53dd77d5a` |
| `BSD/ParaFull.lean` | 342 | `5d346b5ef6b4807a` |
| `BSD/ParaProof.lean` | 211 | `b52208f9798202f6` |
| `BSD/Parallelogram.lean` | 192 | `9342e5264669f581` |
| `BSD/PointHeight.lean` | 122 | `274f4e32a1bd35cc` |
| `BSD/Positivity/Positivity.lean` | 734 | `51db81081039badc` |
| `BSD/Positivity/_check_positivity.lean` | 45 | `b7495c549e8a492a` |
| `BSD/PositivityGRH/PositivityGRH.lean` | 538 | `bd4191bbcfec917e` |
| `BSD/PositivityGRH/_check_positivity_grh.lean` | 22 | `ccb0a99dc22e0eb7` |
| `BSD/PositivityGRH/_lp_check.lean` | 5 | `7fc8e86b9e7cf373` |
| `BSD/Probe389/Probe389.lean` | 301 | `b632c98f4396547d` |
| `BSD/Probe389/_check_probe389.lean` | 30 | `ce79e17f94773a48` |
| `BSD/Probe5077/Probe5077.lean` | 317 | `9fc5c1c3641110dc` |
| `BSD/Probe5077/_check_probe5077.lean` | 28 | `85c1f6c11c5620f3` |
| `BSD/RankLedgerBridge.lean` | 42 | `b30cceb92a138ca4` |
| `BSD/RankLower.lean` | 104 | `cd9a897575a6d90b` |
| `BSD/RankTwo389.lean` | 101 | `7f3dcbbb895a360b` |
| `BSD/Sel2Audit389.lean` | 147 | `5fc96a2247e9feeb` |
| `BSD/Sel2LowerBound.lean` | 45 | `16a1b30039c3b85a` |
| `BSD/SelmerDescent.lean` | 107 | `8de43ab5253d833c` |
| `BSD/SelmerLayer.lean` | 101 | `2329c7c8c054e20a` |
| `BSD/Sha11_389.lean` | 497 | `a39d71f1c75e6f11` |
| `BSD/ShaFreeLayer.lean` | 222 | `33e3db2b69d6d85a` |
| `BSD/ShaPComponent.lean` | 119 | `cc8f5bb63e35cd59` |
| `BSD/Stage2/RankTwoExclusion.lean` | 241 | `bca6d93451aa9b6f` |
| `BSD/Stage2/_check_stage2.lean` | 7 | `158976450ab196b9` |
| `BSD/StmtAlign.lean` | 107 | `27091774075018b9` |
| `BSD/Sym2Height.lean` | 102 | `1604b41a7cfad404` |
| `BSD/SymmetryClosure.lean` | 148 | `23769bc8ea6d71d7` |
| `BSD/SymmetryFormula4.lean` | 244 | `55312a313ef41c84` |
| `BSD/SymmetryReduction.lean` | 137 | `cb4e73d1dfcf68a1` |
| `BSD/Turan2/ExistsFarFromPoints.lean` | 124 | `551d95b3c8b4d671` |
| `BSD/Turan2/HDSucc.lean` | 113 | `c74ec1a82eaf1d6a` |
| `BSD/Turan2/RootNorm.lean` | 147 | `3dfc722410a27be4` |
| `BSD/Turan2/TpCoeffNorm.lean` | 79 | `d6488651ecfb1886` |
| `BSD/Turan2/Turan2Main.lean` | 177 | `85f12a24189d0a88` |
| `BSD/Turan2/_probe_B.lean` | 10 | `76ebfb626ce648bf` |
| `BSD/TwoDescent.lean` | 338 | `9d87f6db57e86707` |
| `BSD/TwoTorsionQuotient.lean` | 284 | `7de02882a0656e60` |
| `BSD/WeakMW.lean` | 87 | `1730e723c6e33e67` |
| `BSD/WeakMWAxiom.lean` | 42 | `0f8dedde1ccc598e` |
| `BSD/ZeroGap/ZeroGap.lean` | 183 | `fcbbb81f448d576b` |
| `BSD/ZeroGap/_check_zero_gap.lean` | 26 | `a765ff7eff8aeebc` |
| `BSD/_audit_20261127.lean` | 17 | `48bf559d15356f25` |
| `BSD/_audit_main.lean` | 6 | `d0ee8fa5966b2617` |
| `BSD/_axcheck.lean` | 5 | `4a8b419531a41963` |
| `BSD/_axcheck2.lean` | 3 | `a7ca4daec0440e1a` |
| `BSD/_axcheck3.lean` | 4 | `a011425e248d8350` |
| `BSD/_axcheck_da.lean` | 5 | `eb0ff12a771b20b8` |
| `BSD/_axcheck_dg.lean` | 5 | `ff5297860ff7d6e3` |
| `BSD/_axcheck_dup.lean` | 6 | `db26de2bb2021074` |
| `BSD/_axcheck_hd.lean` | 5 | `beed43ddd1539516` |
| `BSD/_axcheck_hd2.lean` | 4 | `a2d07f4d95c8c086` |
| `BSD/_axcheck_hn.lean` | 4 | `f14dccefa27a50a9` |
| `BSD/_axcheck_para.lean` | 14 | `fb299f75f93c1aca` |
| `BSD/_axcheck_pf.lean` | 12 | `4adc477a64d7adf2` |
| `BSD/_axcheck_pp.lean` | 7 | `475e797d80bce99b` |
| `BSD/_axcheck_rb.lean` | 8 | `5898b6640c456531` |
| `BSD/_axcheck_rl.lean` | 5 | `10212d77ff19c79d` |
| `BSD/_axcheck_s2.lean` | 3 | `ddae45b75e3a5b94` |
| `BSD/_check_1a.lean` | 5 | `169e0197281990b8` |
| `BSD/_check_1b.lean` | 178 | `9eeb0e81eea8b77f` |
| `BSD/_check_1b2.lean` | 104 | `69729861f40bdbe2` |
| `BSD/_check_2a.lean` | 97 | `c8357a5ae41352fa` |
| `BSD/_check_2a_ax.lean` | 11 | `f06f60cd192a81e6` |
| `BSD/_check_2b.lean` | 95 | `0611c07aa05af42c` |
| `BSD/_check_2b_ax.lean` | 10 | `3667e8975f4d41e8` |
| `BSD/_check_43a1.lean` | 26 | `948c4ad9c43185af` |
| `BSD/_check_E1nonneg.lean` | 13 | `cee09f14a1a2b8ce` |
| `BSD/_check_addsub.lean` | 11 | `ae024d0cddb0573e` |
| `BSD/_check_axioms.lean` | 8 | `3eb5ca445535542d` |
| `BSD/_check_bidegree11.lean` | 7 | `be995d40beaa52a4` |
| `BSD/_check_bsd.lean` | 6 | `226daaf38169aa65` |
| `BSD/_check_c7.lean` | 9 | `f52c2e9f942dac87` |
| `BSD/_check_compact.lean` | 12 | `1d1011587988882a` |
| `BSD/_check_conv.lean` | 57 | `4ceb2322ea65f599` |
| `BSD/_check_debt.lean` | 13 | `a844e1fba5e54fef` |
| `BSD/_check_descentbound.lean` | 7 | `2a3e1800e6aabaae` |
| `BSD/_check_e1.lean` | 130 | `aa6eefae4d7879bc` |
| `BSD/_check_exclusion_reduction.lean` | 19 | `85b89108aae0d0d1` |
| `BSD/_check_exp.lean` | 9 | `b84c7665e533811f` |
| `BSD/_check_g2.lean` | 10 | `54cc03d9e0ce78a8` |
| `BSD/_check_g389_l1.lean` | 16 | `2d12f0bbf2bd3671` |
| `BSD/_check_g5.lean` | 22 | `7ad3fdfa35360505` |
| `BSD/_check_geom.lean` | 23 | `9f894f8927d55e5e` |
| `BSD/_check_geom2.lean` | 17 | `308ee2c5d2750596` |
| `BSD/_check_grh_chain.lean` | 10 | `5c7e38d25cc5db09` |
| `BSD/_check_has.lean` | 25 | `9a161c4f09cf9053` |
| `BSD/_check_has2.lean` | 22 | `13e0b1411d412914` |
| `BSD/_check_hstep2.lean` | 19 | `9d5d2f2c2b8cb4f4` |
| `BSD/_check_hsum.lean` | 16 | `ac1c065b7ef8db1e` |
| `BSD/_check_ind.lean` | 16 | `16c2c07732f0fd9d` |
| `BSD/_check_int.lean` | 40 | `831c8ad5b945d42a` |
| `BSD/_check_intmono.lean` | 20 | `f6d8b2a232f7483f` |
| `BSD/_check_inton.lean` | 29 | `dddae2170e7862d8` |
| `BSD/_check_l01.lean` | 11 | `da832a9f77cac8d8` |
| `BSD/_check_l02.lean` | 18 | `142e32385744f990` |
| `BSD/_check_l03.lean` | 15 | `0d898d2447adf14e` |
| `BSD/_check_l04.lean` | 10 | `aafaa35906421906` |
| `BSD/_check_leibniz_reduction.lean` | 22 | `5836de6e1d844333` |
| `BSD/_check_leibniz_third.lean` | 10 | `c4a0989ff46cc2cb` |
| `BSD/_check_ls5.lean` | 7 | `a09f0d7b3bbbf623` |
| `BSD/_check_mw.lean` | 10 | `fb599c30dfbb889c` |
| `BSD/_check_mw2.lean` | 7 | `c76ac259824895d2` |
| `BSD/_check_mw3.lean` | 8 | `7e60dd63d67072d8` |
| `BSD/_check_nonneg.lean` | 8 | `ffce111b9d93035f` |
| `BSD/_check_parallelogram.lean` | 7 | `2b977a1f92b5731c` |
| `BSD/_check_pi.lean` | 22 | `96d26c51d8a589be` |
| `BSD/_check_pointheight.lean` | 14 | `9eb92bcc718d7ee7` |
| `BSD/_check_pow.lean` | 13 | `a82f52d77d87a67a` |
| `BSD/_check_pow2.lean` | 4 | `bb0beb3618289466` |
| `BSD/_check_rank_two_389.lean` | 8 | `b7f5935e7f5d8730` |
| `BSD/_check_restrict.lean` | 23 | `c239fd05fd128f20` |
| `BSD/_check_selmer_descent.lean` | 14 | `b6fccb43bcd66ec1` |
| `BSD/_check_setint.lean` | 28 | `5b148c328576ced0` |
| `BSD/_check_split.lean` | 42 | `a531b081c78cd057` |
| `BSD/_check_split2.lean` | 42 | `3bf482f941b62aad` |
| `BSD/_check_sumadd.lean` | 12 | `f0cec8ba4e4479f5` |
| `BSD/_check_summable.lean` | 120 | `2c866f2ec00b8bd9` |
| `BSD/_check_symmetry_closure.lean` | 18 | `4270ff92986d2ced` |
| `BSD/_check_symmetry_formula4.lean` | 25 | `155522faea15d0b3` |
| `BSD/_check_symmetry_reduction.lean` | 17 | `1456397678fa8d29` |
| `BSD/_check_tail.lean` | 151 | `bfbde318ed3f4729` |
| `BSD/_check_tail2.lean` | 80 | `4abb874593cb98d7` |
| `BSD/_check_trunc.lean` | 12 | `c11a25bf29d30671` |
| `BSD/_check_tsum.lean` | 30 | `6191e547daf3cac1` |
| `BSD/_check_tsum2.lean` | 20 | `4b2e222487a86b9e` |
| `BSD/_check_tsum3.lean` | 26 | `7df5aaa5894f1e4e` |
| `BSD/_check_union.lean` | 15 | `15bb7341840084ea` |
| `BSD/_check_vol.lean` | 30 | `379e45da260c6a4a` |
| `BSD/_probe_chain.lean` | 22 | `540a63084bdd375e` |
| `BSD/_probe_contdiff.lean` | 16 | `5725c89b6bbff420` |
| `BSD/_probe_exclusion.lean` | 13 | `3d0160faf4a1f507` |
| `BSD/_probe_nat_sq.lean` | 22 | `94bd1f950f51b0fb` |
| `BSD/_probe_pow.lean` | 7 | `3b04113c0d542e9c` |
| `BSD/_probebridge.lean` | 35 | `3c7e38e71429dbdf` |
| `BSD/_probeite.lean` | 11 | `d5e8bb332444c8f9` |
| `BSD/_probepts.lean` | 25 | `039661ef844947a7` |
| `BSD/_probepts2.lean` | 15 | `781c2387d6f58e17` |
| `BSD/_probepts3.lean` | 14 | `d2fdeebf3cac957b` |
| `BSD/_probepts4.lean` | 10 | `08662b07588e38a6` |
| `BSD/_probepts5.lean` | 10 | `5e172a4c3073c4a2` |
| `BSD/_probepts6.lean` | 11 | `d4bd1633a5578f4c` |
| `BSD/_probepts7.lean` | 6 | `7ff5a9bca0da9f35` |
| `BSD/_probepts8.lean` | 26 | `1eef1759938dfd2d` |
| `BSD/_probepts9.lean` | 25 | `cbac20838d5687e3` |
| `BSD/_t1.lean` | 4 | `d1a7482e357999e6` |
| `BSD/_t2.lean` | 7 | `7c19a9e44c45de24` |
| `BSD/_t3.lean` | 4 | `ab4421b2e365ab6a` |
| `BSD/_t4.lean` | 9 | `30ce29b5e8abb18f` |
| `BSD/_t43.lean` | 18 | `02b02a483583faa2` |
| `BSD/_t5.lean` | 19 | `93bafdd092f74541` |
| `BSD/_t_deg.lean` | 13 | `d28b1df4937445d3` |
| `BSD/_t_ev.lean` | 12 | `1d458894abc16981` |
| `BSD/_t_hom.lean` | 23 | `711ec8a5dd94164b` |
| `BSD/_t_mw.lean` | 10 | `eeaadec7f0e1e324` |
| `BSD/_t_rb.lean` | 16 | `73370ad39507db91` |
| `BSD/_t_ring.lean` | 5 | `3aaa820d00ca84d6` |
| `BSD/aE389_table.lean` | 809 | `257ee62a71b3cf81` |
| `BSD/aE5_table.lean` | 807 | `57da49af1040379f` |
| `BSD/aE5_table_43.lean` | 807 | `dcff6f050cc3dde6` |
| `BSD/aE_table.lean` | 105 | `f2bbe1714230be73` |
| `BSD/aE_table_43.lean` | 205 | `b862780197a3c2df` |
| `Dbg_Probe.lean` | 16 | `c31b51802e69477a` |
| `Dbg_Probe2.lean` | 25 | `7a01d99b06cdc727` |
| `Dbg_Probe3.lean` | 10 | `6ee95111cad85b96` |
| `Main.lean` | 5 | `ceda1cf984d42928` |
| `OrderPreservingBijection.lean` | 8 | `e0b90e3bc84cc556` |
| `OrderPreservingBijection/ATF/Basic.lean` | 20 | `701ac2e451f013e0` |
| `OrderPreservingBijection/Basic.lean` | 2 | `a88fef4d3efa63c9` |
| `OrderPreservingBijection/BasicInfrastructure.lean` | 195 | `ebc5a69dba75013c` |
| `OrderPreservingBijection/BijectionPhi/Basic.lean` | 204 | `b41fa488c4a73eb1` |
| `OrderPreservingBijection/Chi5Real.lean` | 104 | `a0c6e955f9589aee` |
| `OrderPreservingBijection/CompletedZeta.lean` | 99 | `efd59038ac2d1db7` |
| `OrderPreservingBijection/ContourIntegral.lean` | 1926 | `fc7c0d0763f0809c` |
| `OrderPreservingBijection/DirichletLZeroWindow.lean` | 123 | `0662599fb100fd36` |
| `OrderPreservingBijection/Dolgopyat/Basic.lean` | 16 | `668c36b0e3f43578` |
| `OrderPreservingBijection/EllipticClasses.lean` | 82 | `e8fcf39266b08883` |
| `OrderPreservingBijection/EllipticClasses/Basic.lean` | 16 | `caf0a4c244570c00` |
| `OrderPreservingBijection/Exceptional/DifferentiableAtFractInt.lean` | 135 | `3e4ae3cc6a69f397` |
| `OrderPreservingBijection/Exceptional/DifferentiableAtMellinSummatory.lean` | 143 | `a027fbe027c1877c` |
| `OrderPreservingBijection/Exceptional/DirichletLZerosEqPrimitiveCharacterZeros.lean` | 84 | `366e349a481f884f` |
| `OrderPreservingBijection/Exceptional/DirichletLZerosEqPrimitiveCharacterZerosStatement.lean` | 14 | `a929e8eba0568387` |
| `OrderPreservingBijection/Exceptional/ExceptionalDirichletZeroUniqueZeroFreeRegion.lean` | 164 | `90112d5d9c733512` |
| `OrderPreservingBijection/Exceptional/ExceptionalZeroInterface.lean` | 30 | `16889b7a1b4ea228` |
| `OrderPreservingBijection/Exceptional/ExistsDirichletLFunctionZeroGapNearOne.lean` | 130 | `83afbf7fda782aa5` |
| `OrderPreservingBijection/Exceptional/ExistsDirichletLFunctionZeroGapNearOneStatement.lean` | 17 | `2ce6b9744802bfc8` |
| `OrderPreservingBijection/Exceptional/ExistsFactorOrder.lean` | 48 | `bc3641af92d22ed5` |
| `OrderPreservingBijection/Exceptional/ExistsLeNormLFunctionOne.lean` | 373 | `0c58203c1bfb9393` |
| `OrderPreservingBijection/Exceptional/ExistsNormDerivLFunctionLe.lean` | 105 | `31b25e72ae31ee46` |
| `OrderPreservingBijection/Exceptional/LFunctionConjEqZero.lean` | 327 | `fa107ce3cee746d1` |
| `OrderPreservingBijection/Exceptional/LFunctionEqTsumOfOneLt.lean` | 275 | `f4277278092104ad` |
| `OrderPreservingBijection/Exceptional/LogDerivDirichletLFunctionLocalZeroSum.lean` | 100 | `e997dd8a826ac9e1` |
| `OrderPreservingBijection/Exceptional/LogDerivDirichletLFunctionLocalZeroSumStatement.lean` | 15 | `8e712994ff2285a9` |
| `OrderPreservingBijection/Exceptional/LogDerivRiemannZetaLocalZeroSum.lean` | 150 | `97e822d32f1fdd31` |
| `OrderPreservingBijection/Exceptional/LogDerivRiemannZetaLocalZeroSumStatement.lean` | 15 | `8682d157174485a1` |
| `OrderPreservingBijection/Exceptional/LogDerivativeBound.lean` | 91 | `0e757569be2a9cb9` |
| `OrderPreservingBijection/Exceptional/NegReLogDerivPrincipalLFunctionLe.lean` | 170 | `457b97fdcd61cf10` |
| `OrderPreservingBijection/Exceptional/NegReLogDerivPrincipalLFunctionLeStatement.lean` | 15 | `99db3e9f1d8798d5` |
| `OrderPreservingBijection/Exceptional/NegSumLogDerivNonneg.lean` | 60 | `57d6dc93c60a98c8` |
| `OrderPreservingBijection/Exceptional/NormOneSubConjMul.lean` | 262 | `1e3862678800980b` |
| `OrderPreservingBijection/Exceptional/OrderNeTop.lean` | 211 | `2d5dd999c4b7f900` |
| `OrderPreservingBijection/Exceptional/PrimeCountAsymptoticInProgressions.lean` | 150 | `0cee53525035421b` |
| `OrderPreservingBijection/Exceptional/SmoothedRemainderRealIntegralFormula.lean` | 171 | `90854f2e5c73e40b` |
| `OrderPreservingBijection/Exceptional/Statement.lean` | 40 | `22c052ec93b4cec6` |
| `OrderPreservingBijection/Exceptional/TsumOneDivRpowLe.lean` | 102 | `0e383b00b1a67e02` |
| `OrderPreservingBijection/Exceptional/ZeroFreePrincipal.lean` | 343 | `a9e81d022085bee4` |
| `OrderPreservingBijection/Exceptional/ZerosDisc.lean` | 54 | `c85ea94fc992d4b4` |
| `OrderPreservingBijection/Exceptional/ZetaEqSubIntegralFract.lean` | 75 | `7effa3a35d6fcce4` |
| `OrderPreservingBijection/HeatKernel.lean` | 397 | `ccd2fb65a6d69f49` |
| `OrderPreservingBijection/HeatKernelConvolution.lean` | 1521 | `1d74c2e11a721236` |
| `OrderPreservingBijection/HeatKernelSemigroup.lean` | 88 | `17ea29acfc77e33b` |
| `OrderPreservingBijection/HeckeBridge.lean` | 129 | `f9916fec2a781d30` |
| `OrderPreservingBijection/HyperbolicIdentity.lean` | 142 | `320d2c018b074afb` |
| `OrderPreservingBijection/HyperbolicLaplacian.lean` | 95 | `df8f49f5871cd1e7` |
| `OrderPreservingBijection/HyperbolicMeasure.lean` | 53 | `479885a0d83b7bff` |
| `OrderPreservingBijection/InnerProduct.lean` | 181 | `3baf443e05b7dbe1` |
| `OrderPreservingBijection/Interpolation.lean` | 908 | `840e302352671d94` |
| `OrderPreservingBijection/JL/Basic.lean` | 18 | `8731860a784511dc` |
| `OrderPreservingBijection/LSeriesConj.lean` | 106 | `5eeec856708cdd2f` |
| `OrderPreservingBijection/LaplacianBeltrami.lean` | 128 | `cf588d2efca07ab2` |
| `OrderPreservingBijection/LaplacianBeltramiX.lean` | 132 | `372241c62bf6e16d` |
| `OrderPreservingBijection/MainTheorem.lean` | 16 | `796be8eb4d6ad491` |
| `OrderPreservingBijection/ManifoldInfrastructure.lean` | 627 | `85a0cada753257af` |
| `OrderPreservingBijection/MellinInfrastructure.lean` | 351 | `22d77534d6195860` |
| `OrderPreservingBijection/MollifiedFunction.lean` | 97 | `777157caf380055f` |
| `OrderPreservingBijection/QuadraticFieldFive.lean` | 2332 | `6c525cd267315714` |
| `OrderPreservingBijection/StatementAlign.lean` | 89 | `d06c5e8c416e38ae` |
| `OrderPreservingBijection/SummabilityInfrastructure.lean` | 67 | `80603ec96c0b0726` |
| `OrderPreservingBijection/SylvesterInertia.lean` | 411 | `a15748d154f3e6bb` |
| `OrderPreservingBijection/Weil/Basic.lean` | 19 | `0842e97a7cca4ae6` |
| `OrderPreservingBijection/WeilGramConcrete.lean` | 257 | `65732d2cecb1861c` |
| `OrderPreservingBijection/WeilGramSharp.lean` | 105 | `6a7c6944dbdba9ac` |
| `OrderPreservingBijection/ZetaZeros.lean` | 1256 | `0e88174d3324de17` |
| `OrderPreservingBijection/_check2.lean` | 12 | `bf02cb3520302585` |
| `OrderPreservingBijection/_check_rh.lean` | 18 | `6051d9e375a480dc` |
| `OrderPreservingBijection/_probe2.lean` | 27 | `6886a9e4e3112614` |
| `OrderPreservingBijection/stage_3.lean` | 1446 | `ab4ee6f6cb58c62c` |
| `OrderPreservingBijection/stage_4.lean` | 6207 | `6e969b09e7d84a77` |
| `OrderPreservingBijection/stage_4_before_contour_shift.lean` | 5440 | `e45c24d5226a9db4` |
| `OrderPreservingBijection/stage_4_before_dolgopyat.lean` | 5440 | `e78a0759a87fd2ec` |
| `OrderPreservingBijection/stage_4_before_downgrade.lean` | 5440 | `f15c7b8e8edff742` |
| `OrderPreservingBijection/stage_4_before_h821.lean` | 5353 | `3ebceff89b893f05` |
| `OrderPreservingBijection/stage_4_before_h821_v2.lean` | 5365 | `2a4786d0392d9f08` |
| `OrderPreservingBijection/stage_4_before_h821_v4.lean` | 5365 | `2a4786d0392d9f08` |
| `OrderPreservingBijection/stage_4_before_h821_v5.lean` | 5365 | `2a4786d0392d9f08` |
| `OrderPreservingBijection/stage_4_before_h822_v2.lean` | 5353 | `3ebceff89b893f05` |
| `OrderPreservingBijection/stage_4_before_h83.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v10.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v11.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v12.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v13.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v2.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v3.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v4.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v5.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v6.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v7.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v8.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h83_v9.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h91.lean` | 5388 | `e0dc437158b8748b` |
| `OrderPreservingBijection/stage_4_before_h91_step3.lean` | 5388 | `42b0cff22c71ce1d` |
| `OrderPreservingBijection/stage_4_before_h91_v2.lean` | 5388 | `e0dc437158b8748b` |
| `OrderPreservingBijection/stage_4_before_h91_v3.lean` | 5388 | `e0dc437158b8748b` |
| `OrderPreservingBijection/stage_4_before_h91_v4.lean` | 5388 | `e0dc437158b8748b` |
| `OrderPreservingBijection/stage_4_before_h92.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h92_downgrade.lean` | 5464 | `368e250478597080` |
| `OrderPreservingBijection/stage_4_before_h92_v2.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h92_v3.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h92_v4.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h92_v5.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h92_v6.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h92_v7.lean` | 5418 | `1eec929d5ab344d5` |
| `OrderPreservingBijection/stage_4_before_h_dirichlet_eq.lean` | 5440 | `be4beaae477f90fc` |
| `OrderPreservingBijection/stage_4_before_h_main2.lean` | 5440 | `9f057999d1db5288` |
| `OrderPreservingBijection/stage_4_before_h_mellin_inversion.lean` | 5440 | `621d6749ce17b03f` |
| `OrderPreservingBijection/stage_4_before_jlSpectrumMap_finite_fibers.lean` | 5440 | `f807ec2b165cc92f` |
| `OrderPreservingBijection/stage_4_before_jl_sorries.lean` | 5440 | `83cea768ab7402ca` |
| `OrderPreservingBijection/stage_4_before_last_5.lean` | 5440 | `7ff8a62cab45ceff` |
| `OrderPreservingBijection/stage_4_before_nontrivial_zero.lean` | 5440 | `225d015093ec23a9` |
| `OrderPreservingBijection/stage_4_before_perron.lean` | 5323 | `4d0a7e3d014a7531` |
| `OrderPreservingBijection/stage_4_before_perron2.lean` | 5323 | `4d0a7e3d014a7531` |
| `OrderPreservingBijection/stage_4_before_perron3.lean` | 5323 | `4d0a7e3d014a7531` |
| `OrderPreservingBijection/stage_4_before_perron4.lean` | 5323 | `4d0a7e3d014a7531` |
| `OrderPreservingBijection/stage_4_before_perron5.lean` | 5353 | `3ebceff89b893f05` |
| `OrderPreservingBijection/stage_4_before_triangle_ineq.lean` | 5440 | `329f42124e6d79ed` |
| `OrderPreservingBijection/stage_4_before_zero_counting.lean` | 5440 | `801cfb93057f4708` |
| `OrderPreservingBijection/stage_4_before_zero_weighted.lean` | 5440 | `fdf9680454a0652d` |
| `OrderPreservingBijection/stage_4_m.lean` | 3686 | `8b3ca0dfde71b369` |
| `OrderPreservingBijection/test_abs_ineq.lean` | 19 | `af41a00fb33fcca6` |
| `OrderPreservingBijection/test_bounded_discrete.lean` | 38 | `6ee0d53ef76e394c` |
| `OrderPreservingBijection/test_bounded_discrete2.lean` | 95 | `a80d98fd2319cf2f` |
| `OrderPreservingBijection/test_bounded_discrete3.lean` | 30 | `0793ee8dcfd41ccf` |
| `OrderPreservingBijection/test_compact_api.lean` | 14 | `29e25d6c9d183c68` |
| `OrderPreservingBijection/test_complex_ring.lean` | 16 | `fe186780eb1e7b38` |
| `OrderPreservingBijection/test_convex.lean` | 24 | `d7bba417dd19fd0a` |
| `OrderPreservingBijection/test_cos_api.lean` | 14 | `c3c24f6b1b2cf607` |
| `OrderPreservingBijection/test_det_factor.lean` | 82 | `9c2cbf4dbff9ef90` |
| `OrderPreservingBijection/test_downgrade_easy.lean` | 37 | `854f30f628740e32` |
| `OrderPreservingBijection/test_eigenfunction_cancellation.lean` | 45 | `c717a94f8223956f` |
| `OrderPreservingBijection/test_exists_base.lean` | 169 | `132178065bdc65ee` |
| `OrderPreservingBijection/test_exists_n.lean` | 112 | `c79ef594d1019a7c` |
| `OrderPreservingBijection/test_exp_nat.lean` | 14 | `9eb41025b2b7370c` |
| `OrderPreservingBijection/test_fin_iunion.lean` | 26 | `3939e57559d116b1` |
| `OrderPreservingBijection/test_finite_api.lean` | 14 | `0b2c6c9127046982` |
| `OrderPreservingBijection/test_finset_sum.lean` | 27 | `b2b7486940d73e2f` |
| `OrderPreservingBijection/test_finset_sum2.lean` | 30 | `79f3d4f7a9438295` |
| `OrderPreservingBijection/test_finset_sum3.lean` | 39 | `0e9da54c98d83d4f` |
| `OrderPreservingBijection/test_finset_sum4.lean` | 36 | `3aa4c03bf149ab39` |
| `OrderPreservingBijection/test_finset_sum5.lean` | 40 | `fdf02b9afe1b00c1` |
| `OrderPreservingBijection/test_g_convex.lean` | 31 | `8baff2d41da03dc4` |
| `OrderPreservingBijection/test_general_rpow_ineq.lean` | 115 | `1a8dd0e2d9aa4596` |
| `OrderPreservingBijection/test_indicator.lean` | 51 | `ae0d40068fd78cc9` |
| `OrderPreservingBijection/test_integrable_of_bound.lean` | 9 | `d4d2ab0a61860f0c` |
| `OrderPreservingBijection/test_integral_api.lean` | 12 | `cf4156a5ed0c76a3` |
| `OrderPreservingBijection/test_integral_deriv.lean` | 43 | `56c6626c5f38652b` |
| `OrderPreservingBijection/test_integral_mono.lean` | 9 | `8d48ab607357da97` |
| `OrderPreservingBijection/test_integral_rpow.lean` | 129 | `6272abf4b1adac45` |
| `OrderPreservingBijection/test_integral_rpow_before_fix.lean` | 129 | `6272abf4b1adac45` |
| `OrderPreservingBijection/test_integral_rpow_before_fix_v3.lean` | 129 | `6272abf4b1adac45` |
| `OrderPreservingBijection/test_integral_zero.lean` | 8 | `fde0532e390ed043` |
| `OrderPreservingBijection/test_integral_zero2.lean` | 8 | `0ddf11812747b3d0` |
| `OrderPreservingBijection/test_integral_zero3.lean` | 6 | `dcef009585e0ea19` |
| `OrderPreservingBijection/test_interval_indicator.lean` | 148 | `0930d3ad9a8c6559` |
| `OrderPreservingBijection/test_inv_api.lean` | 13 | `46f0504cf64802e8` |
| `OrderPreservingBijection/test_isunit_api.lean` | 16 | `49f91490724f4885` |
| `OrderPreservingBijection/test_linear_basic.lean` | 18 | `08a791f5a7c96c05` |
| `OrderPreservingBijection/test_matrix_api.lean` | 14 | `69189c090d79760b` |
| `OrderPreservingBijection/test_matrix_inv.lean` | 89 | `0d7e08dba3e079db` |
| `OrderPreservingBijection/test_matrix_lemmas.lean` | 76 | `85dd88fd882b35be` |
| `OrderPreservingBijection/test_mellin_eq.lean` | 53 | `72503b56cbe1f031` |
| `OrderPreservingBijection/test_mellin_integral_bound.lean` | 361 | `881dd49fd05fc2f7` |
| `OrderPreservingBijection/test_mellin_integral_bound2.lean` | 241 | `00025c6c43b0da85` |
| `OrderPreservingBijection/test_mellin_pow.lean` | 50 | `6871652cbbe3462f` |
| `OrderPreservingBijection/test_mellin_pow2.lean` | 28 | `bec395fc790356c3` |
| `OrderPreservingBijection/test_mellin_pow3.lean` | 31 | `9e996e4f36e07768` |
| `OrderPreservingBijection/test_mellin_pow4.lean` | 58 | `b8f774eadf6c9718` |
| `OrderPreservingBijection/test_mul_inv.lean` | 13 | `bd3b3a8844fece44` |
| `OrderPreservingBijection/test_n_point_aux.lean` | 53 | `9e6467fdb35f9888` |
| `OrderPreservingBijection/test_n_point_final.lean` | 97 | `951a1edb91d46d24` |
| `OrderPreservingBijection/test_n_point_final2.lean` | 104 | `9f189230ec5f0fa6` |
| `OrderPreservingBijection/test_n_point_interp.lean` | 136 | `807959a3c12e884a` |
| `OrderPreservingBijection/test_n_point_v3.lean` | 98 | `8535ba4835fba3e9` |
| `OrderPreservingBijection/test_n_point_v4.lean` | 101 | `9fc1738c4140693d` |
| `OrderPreservingBijection/test_n_point_v5.lean` | 108 | `69343bfbebe53c69` |
| `OrderPreservingBijection/test_n_point_v6.lean` | 117 | `0d89d840381ab637` |
| `OrderPreservingBijection/test_nonsing_inv.lean` | 15 | `3b15fbabe2136689` |
| `OrderPreservingBijection/test_perron_step5.lean` | 15 | `a52d0c08d8bba9c9` |
| `OrderPreservingBijection/test_poincare_inequality.lean` | 188 | `aa8bbc45de8aa1f0` |
| `OrderPreservingBijection/test_poly_roots.lean` | 16 | `efa774da069a3888` |
| `OrderPreservingBijection/test_real_pow_api.lean` | 16 | `28133081a5be58c4` |
| `OrderPreservingBijection/test_rpow.lean` | 8 | `a68a70d05222244e` |
| `OrderPreservingBijection/test_rpow_ineq.lean` | 178 | `f65808c2e786f0a6` |
| `OrderPreservingBijection/test_set_integral_const_mul.lean` | 16 | `e6366ca0184e7ac8` |
| `OrderPreservingBijection/test_shimuraLift_linear.lean` | 50 | `3d6a91debc447f22` |
| `OrderPreservingBijection/test_uniform_discrete.lean` | 113 | `3c243cb01a6aa6f6` |
| `OrderPreservingBijection/test_uniform_discrete2.lean` | 77 | `cfd1159ca5fe5266` |
| `OrderPreservingBijection/test_uniform_discrete3.lean` | 74 | `893b7709a3a2bd0f` |
| `OrderPreservingBijection/test_uniform_discrete4.lean` | 74 | `80ca8e080993276d` |
| `OrderPreservingBijection/test_uniform_discrete5.lean` | 86 | `1814e3739f9ae1fb` |
| `OrderPreservingBijection/test_uniform_discrete6.lean` | 101 | `f5bffaa85749c9d9` |
| `OrderPreservingBijection/test_uniform_discrete7.lean` | 68 | `8c863318135acd9b` |
| `OrderPreservingBijection/test_uniform_discrete8.lean` | 80 | `c7924d350229cd76` |
| `OrderPreservingBijection/test_vandermonde1.lean` | 20 | `7c05f8775ad08b14` |
| `OrderPreservingBijection/test_vandermonde_api.lean` | 15 | `fd603534945b28ea` |
| `OrderPreservingBijection/test_vandermonde_def.lean` | 16 | `8a1b6c0fdb40daea` |
| `OrderPreservingBijection/test_zeta_zero_condition.lean` | 65 | `7710c3e15adbc8ff` |
| `QRH.lean` | 41 | `160473ca5b498d5b` |
| `QRH/2026-11-27/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-11-27/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-11-27/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-11-27/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-11-27/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-11-27/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-11-27/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-01/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-01/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-01/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-01/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-01/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-01/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-01/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-03/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-03/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-03/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-03/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-03/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-03/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-03/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-04/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-04/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-04/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-04/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-04/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-04/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-04/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-05/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-05/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-05/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-05/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-05/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-05/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-05/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-07/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-07/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-07/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-07/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-07/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-07/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-07/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-11/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-11/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-11/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-11/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-11/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-11/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-11/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-14/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-14/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-14/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-14/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-14/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-14/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-14/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-15/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-15/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-15/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-15/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-15/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-15/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-15/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/2026-12-19/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `QRH/2026-12-19/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `QRH/2026-12-19/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `QRH/2026-12-19/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/2026-12-19/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/2026-12-19/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `QRH/2026-12-19/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `QRH/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `QRH/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `QRH/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `_a3_ax.lean` | 23 | `f8260452febc8ebb` |
| `_a4_ax.lean` | 17 | `cb186d06be40e910` |
| `_a4_p5.lean` | 196 | `002bc8e8a0e4480f` |
| `_b_ax.lean` | 8 | `692f6eb24da05d55` |
| `_check.lean` | 5 | `4d4c70d191cb7350` |
| `_check_axioms.lean` | 8 | `6da981b7fe84d6f8` |
| `_check_enum.lean` | 6 | `07afa7eafd561e93` |
| `_check_foundation.lean` | 25 | `3652a060880a2d48` |
| `_check_stmt.lean` | 5 | `0686ffff2863ee23` |
| `_chk37.lean` | 8 | `e0007ab3db627aba` |
| `_conj_ax2.lean` | 5 | `ac506c61c48db284` |
| `_conjglobal_ax.lean` | 3 | `c8beee5d2f8fb6c0` |
| `_incons_ax.lean` | 139 | `5e98b0667e99d144` |
| `_n3_ax.lean` | 12 | `70991b81970c9c83` |
| `_nl_ax.lean` | 8 | `dd4996671f253afa` |
| `_probe.lean` | 58 | `9a6cf8c54b2fb1c5` |
| `_probe/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `_probe/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `_probe/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `_probe/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `_probe2.lean` | 26 | `791a8084b12f300a` |
| `_probe_exc.lean` | 25 | `4b32ac94e9659f16` |
| `_probe_g1.lean` | 7 | `d373533cfaf9683e` |
| `_probe_g1b.lean` | 10 | `fd2fc4378b7e585f` |
| `_probe_g1c.lean` | 13 | `f4200a4418523b2c` |
| `_probe_main.lean` | 3 | `0132f251f8785539` |
| `_probe_names.lean` | 7 | `ca93df8b4a891920` |
| `_probe_pdelta.lean` | 23 | `dff6302980dabb27` |
| `_s71_ax.lean` | 7 | `61b08b3863b289d3` |
| `_term_test.lean` | 6 | `a146e9be3802562e` |
| `_tri_ax.lean` | 23 | `dbd9d5a43323f629` |
| `archive/snapshots/qrh/2026-10-27/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-10-27/QRH.lean` | 30 | `44c410cbe3d6b182` |
| `archive/snapshots/qrh/2026-10-27/S7_1_Core.lean` | 405 | `aade1435deed28c5` |
| `archive/snapshots/qrh/2026-10-27/S7_1_Main.lean` | 704 | `74e77f4960554a7c` |
| `archive/snapshots/qrh/2026-10-27/S7_1_Stage3.lean` | 929 | `d56e26fb750baf28` |
| `archive/snapshots/qrh/2026-10-29/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-10-29/S7_1_Core.lean` | 468 | `b79d250ccd56b1f9` |
| `archive/snapshots/qrh/2026-10-29/S7_1_Main.lean` | 1236 | `54c9658650ff0e54` |
| `archive/snapshots/qrh/2026-10-29/S7_1_Stage3.lean` | 966 | `ce35213230c10976` |
| `archive/snapshots/qrh/2026-10-30/S7_1_Core.lean` | 946 | `11d23b3defd7abe9` |
| `archive/snapshots/qrh/2026-10-30/S7_1_Main.lean` | 1236 | `54c9658650ff0e54` |
| `archive/snapshots/qrh/2026-10-30/S7_1_Stage3.lean` | 1204 | `33884a3eccca97a1` |
| `archive/snapshots/qrh/2026-11-01/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-11-01/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/2026-11-01/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/2026-11-01/S7_1_Core.lean` | 946 | `11d23b3defd7abe9` |
| `archive/snapshots/qrh/2026-11-01/S7_1_Main.lean` | 1236 | `54c9658650ff0e54` |
| `archive/snapshots/qrh/2026-11-01/S7_1_Stage3.lean` | 2111 | `e406f9417f926544` |
| `archive/snapshots/qrh/2026-11-01/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/snapshots/qrh/2026-11-02/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-11-02/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/2026-11-02/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/2026-11-02/S7_1_Core.lean` | 946 | `11d23b3defd7abe9` |
| `archive/snapshots/qrh/2026-11-02/S7_1_Main.lean` | 1236 | `54c9658650ff0e54` |
| `archive/snapshots/qrh/2026-11-02/S7_1_Stage3.lean` | 2111 | `e406f9417f926544` |
| `archive/snapshots/qrh/2026-11-02/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/snapshots/qrh/2026-11-04/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-11-04/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/2026-11-04/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/2026-11-04/S7_1_Core.lean` | 946 | `11d23b3defd7abe9` |
| `archive/snapshots/qrh/2026-11-04/S7_1_Main.lean` | 1236 | `54c9658650ff0e54` |
| `archive/snapshots/qrh/2026-11-04/S7_1_Stage3.lean` | 2111 | `e406f9417f926544` |
| `archive/snapshots/qrh/2026-11-04/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/snapshots/qrh/2026-11-22/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-11-22/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/2026-11-22/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/2026-11-22/S7_1_Core.lean` | 946 | `11d23b3defd7abe9` |
| `archive/snapshots/qrh/2026-11-22/S7_1_Main.lean` | 1236 | `54c9658650ff0e54` |
| `archive/snapshots/qrh/2026-11-22/S7_1_Stage3.lean` | 2111 | `e406f9417f926544` |
| `archive/snapshots/qrh/2026-11-22/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/snapshots/qrh/2026-11-23/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-11-23/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/2026-11-23/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/2026-11-23/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `archive/snapshots/qrh/2026-11-23/S7_1_Main.lean` | 1424 | `cc83687644e00b6c` |
| `archive/snapshots/qrh/2026-11-23/S7_1_Stage3.lean` | 2144 | `ec6b94b31533b0dd` |
| `archive/snapshots/qrh/2026-11-23/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/snapshots/qrh/2026-11-25/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/2026-11-25/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/2026-11-25/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/2026-11-25/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `archive/snapshots/qrh/2026-11-25/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `archive/snapshots/qrh/2026-11-25/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `archive/snapshots/qrh/2026-11-25/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/snapshots/qrh/_legacy/QRH_root_module_legacy.lean` | 30 | `44c410cbe3d6b182` |
| `archive/snapshots/qrh/latest/Dbg_Khat.lean` | 630 | `4ae52521f0bc65a3` |
| `archive/snapshots/qrh/latest/Probe_f0.lean` | 27 | `28bae8b77530e823` |
| `archive/snapshots/qrh/latest/Probe_norm.lean` | 26 | `ff1f2b3a6a5de79a` |
| `archive/snapshots/qrh/latest/S7_1_Core.lean` | 1216 | `66a29eac747724f3` |
| `archive/snapshots/qrh/latest/S7_1_Main.lean` | 1942 | `b6c87dd74f126a9d` |
| `archive/snapshots/qrh/latest/S7_1_Stage3.lean` | 2145 | `7b51405d26740aa5` |
| `archive/snapshots/qrh/latest/Test_import.lean` | 38 | `0d85736542ff4bb3` |
| `archive/stage_4_before_contour_shift.lean` | 5440 | `e45c24d5226a9db4` |
| `archive/stage_4_before_dolgopyat.lean` | 5440 | `e78a0759a87fd2ec` |
| `archive/stage_4_before_downgrade.lean` | 5440 | `f15c7b8e8edff742` |
| `archive/stage_4_before_h821.lean` | 5353 | `3ebceff89b893f05` |
| `archive/stage_4_before_h821_v2.lean` | 5365 | `2a4786d0392d9f08` |
| `archive/stage_4_before_h821_v4.lean` | 5365 | `2a4786d0392d9f08` |
| `archive/stage_4_before_h821_v5.lean` | 5365 | `2a4786d0392d9f08` |
| `archive/stage_4_before_h822_v2.lean` | 5353 | `3ebceff89b893f05` |
| `archive/stage_4_before_h83.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v10.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v11.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v12.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v13.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v2.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v3.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v4.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v5.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v6.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v7.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v8.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h83_v9.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h91.lean` | 5388 | `e0dc437158b8748b` |
| `archive/stage_4_before_h91_step3.lean` | 5388 | `42b0cff22c71ce1d` |
| `archive/stage_4_before_h91_v2.lean` | 5388 | `e0dc437158b8748b` |
| `archive/stage_4_before_h91_v3.lean` | 5388 | `e0dc437158b8748b` |
| `archive/stage_4_before_h91_v4.lean` | 5388 | `e0dc437158b8748b` |
| `archive/stage_4_before_h92.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h92_downgrade.lean` | 5464 | `368e250478597080` |
| `archive/stage_4_before_h92_v2.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h92_v3.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h92_v4.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h92_v5.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h92_v6.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h92_v7.lean` | 5418 | `1eec929d5ab344d5` |
| `archive/stage_4_before_h_dirichlet_eq.lean` | 5440 | `be4beaae477f90fc` |
| `archive/stage_4_before_h_main2.lean` | 5440 | `9f057999d1db5288` |
| `archive/stage_4_before_h_mellin_inversion.lean` | 5440 | `621d6749ce17b03f` |
| `archive/stage_4_before_jlSpectrumMap_finite_fibers.lean` | 5440 | `f807ec2b165cc92f` |
| `archive/stage_4_before_jl_sorries.lean` | 5440 | `83cea768ab7402ca` |
| `archive/stage_4_before_last_5.lean` | 5440 | `7ff8a62cab45ceff` |
| `archive/stage_4_before_nontrivial_zero.lean` | 5440 | `225d015093ec23a9` |
| `archive/stage_4_before_perron.lean` | 5323 | `4d0a7e3d014a7531` |
| `archive/stage_4_before_perron2.lean` | 5323 | `4d0a7e3d014a7531` |
| `archive/stage_4_before_perron3.lean` | 5323 | `4d0a7e3d014a7531` |
| `archive/stage_4_before_perron4.lean` | 5323 | `4d0a7e3d014a7531` |
| `archive/stage_4_before_perron5.lean` | 5353 | `3ebceff89b893f05` |
| `archive/stage_4_before_triangle_ineq.lean` | 5440 | `329f42124e6d79ed` |
| `archive/stage_4_before_zero_counting.lean` | 5440 | `801cfb93057f4708` |
| `archive/stage_4_before_zero_weighted.lean` | 5440 | `fdf9680454a0652d` |
| `mellin_eq_block.lean` | 21 | `43dc9ba8b8ce8bd1` |
| `proof_block.lean` | 63 | `46b3ddd45a0af62d` |
| `proof_body.lean` | 40 | `9c89cafefc530106` |
| `test_api.lean` | 17 | `f10e7a279e9de23c` |
| `test_api2.lean` | 20 | `fae9dfbc62056806` |
| `test_api_search.lean` | 25 | `2dffb6556578e104` |
| `test_api_search2.lean` | 21 | `41bd85a82b92c9de` |
| `test_card_bound.lean` | 40 | `1d14b56f103f3f30` |
| `test_ceil.lean` | 15 | `cfa8aa02e3fe752a` |
| `test_exists_layer.lean` | 42 | `621f73aea2f71b77` |
| `test_exists_layer2.lean` | 44 | `945ee5d112b82000` |
| `test_exists_layer3.lean` | 45 | `78dcd7429f774774` |
| `test_fiber.lean` | 4 | `2021f12ccaed92db` |
| `test_fiber2.lean` | 5 | `94760b377f477c87` |
| `test_fiber3.lean` | 5 | `daa1827494ef906a` |
| `test_fold_api.lean` | 17 | `4d2bf415515c0b70` |
| `test_full_summable.lean` | 109 | `a48e5e28d63f602f` |
| `test_full_summable2.lean` | 143 | `79a2beb042c5aa67` |
| `test_full_summable3.lean` | 157 | `614a9e341c05716d` |
| `test_full_summable4.lean` | 144 | `cb0780152ece592b` |
| `test_full_summable5.lean` | 254 | `739e22a2fcef185e` |
| `test_full_summable6.lean` | 256 | `b62f3c38ff1ce6f9` |
| `test_full_summable7.lean` | 266 | `890e0daadca3ad5f` |
| `test_full_summable8.lean` | 266 | `94afa821f5ec2a62` |
| `test_full_summable9.lean` | 283 | `b092be6f4d140aef` |
| `test_layer.lean` | 26 | `1b048cbd1c06b6f7` |
| `test_layer_card.lean` | 95 | `860cadc3a4eea97d` |
| `test_layer_card2.lean` | 94 | `233faa09f016b92e` |
| `test_layer_card3.lean` | 109 | `8fb80cbd30db20e2` |
| `test_layer_card4.lean` | 112 | `2252efd0972b61d3` |
| `test_layer_card5.lean` | 113 | `3a6d06fd768a853d` |
| `test_layer_card6.lean` | 113 | `b2836f8f7eb11951` |
| `test_layer_sum.lean` | 117 | `f2a89db9bb325b19` |
| `test_layer_sum2.lean` | 125 | `db5edfef43ce4217` |
| `test_layer_sum3.lean` | 124 | `027e811eeff84c19` |
| `test_layer_sum4.lean` | 147 | `9ddad7419da75af6` |
| `test_namespace.lean` | 29 | `9cc23d528d568578` |
| `test_obstacles.lean` | 48 | `bd2563ceb67ce3c2` |
| `test_point_bound.lean` | 29 | `f73b56a827879790` |
| `test_point_bound2.lean` | 36 | `c43518465f59368a` |
| `test_point_bound3.lean` | 37 | `3b203774d3954447` |
| `test_point_bound4.lean` | 40 | `dc13d6eaca29527e` |
| `test_rpow_logb.lean` | 8 | `35d2f0f8e00e1b38` |
| `test_search_summable.lean` | 25 | `f082d16fbdc3d2a3` |
| `test_small_fin.lean` | 22 | `b3455e47efca2cd3` |
| `test_small_fin2.lean` | 55 | `1e0a51bcd756230a` |
| `test_small_fin3.lean` | 59 | `570c388904fff3ff` |
| `test_sum_bound.lean` | 49 | `8edd5df492d90823` |
| `test_sum_bound2.lean` | 62 | `f72a3279ba6132d0` |
| `test_sum_bound3.lean` | 66 | `0accdca0681b8289` |
| `test_sum_le_tsum.lean` | 16 | `15c47fe50e91558d` |
| `test_summable_api.lean` | 18 | `891f7919e0050b7e` |
| `test_summable_geom.lean` | 45 | `175df0f13ca01a77` |
| `test_summable_geom2.lean` | 53 | `9b2a3d3f7fed241d` |
| `test_summable_geom3.lean` | 41 | `7141823f0bc990ac` |
| `test_summable_geom4.lean` | 55 | `785dce4ea8187605` |
| `test_summable_geom5.lean` | 57 | `56ba100a5937e347` |
| `test_summable_geom6.lean` | 62 | `7022ff26dc3012f0` |
| `test_summable_geom7.lean` | 66 | `521bdcf7213fcba8` |
| `test_summable_geom8.lean` | 38 | `08f7ad536153c3cd` |
| `test_summable_geom9.lean` | 32 | `cd5aaef575d16894` |
| `test_summable_search2.lean` | 17 | `9ce134118c652860` |
| `test_tsum_api.lean` | 12 | `7adc121b8eb0ffe8` |
| `test_tsum_search.lean` | 14 | `7dbb53cbbf51f641` |
| `track_sorry.lean` | 87 | `97cd269f470e435d` |

（sha256 列只显示前 16 位；全值由 `清单 sha256` 覆盖，不需要逐行核对。）

