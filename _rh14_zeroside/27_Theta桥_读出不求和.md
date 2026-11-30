# Theta 桥：读出不求和

## 多项式 theta 到数论 theta 的机制拆解（接 26 号 §3 之后）

本文接 26 号《主链总结：两面账》。26 号把主链压成五段，其中 S3（L10–L14）只用一句话带过：\(\theta \to 1/2+\delta\)。那一句背后是 theta 段，也是全链唯一一处“多项式对象”与“数论对象”必须对上的地方。本文只解这一段：**Alpöge–Claude 的 theta 提升到底怎么建，桥搭在哪一步，承重落在哪一层。**

证据全部取自镜像库 `RH_14`（Lean v4.33.1），行号即源码行号，可逐条复核。

## §0 一句话结论

**这座桥不是 Siegel–Weil 等式，是“读出 + 交换 + 单射”三件套。** 数论 theta 在库里的身份不是“格点求和得到的级数”，而是“archimedean 向量在有理切片上除掉 Gauss 因子之后的余项”，由 `Reads` 一个定义直接给出；theta 提升的动作被降为一条交换律（Weil 表示作用 = 数论侧乘一个显式标量）；可逆性由 theta 值的单射保证。**Poisson 求和在这一段完全没有出现**，函数方程、幺正性、光滑性全部作为结构字段（前提）被下游消费。

## §1 三个对象，不是两个

谈“桥”之前必须先把三段分清。库里不是“多项式 theta → 数论 theta”一跃，中间还夹着一个 Fock 向量。

**表 1　theta 段的三个对象**

| 段 | 对象 | 类型与谓词 | 位置 |
| --- | --- | --- | --- |
| 多项式侧 | 系数 \(\varphi\) | `TF V.rank g`；`IsSB φ`（局部常值 + 紧支） | `SWXSDefs.lean:251` |
| Fock 侧 | 向量 \(f\) | \(f : \mathrm{WO}(V,W) \to \mathbb{C}\)；`IsFockVacAt f` | `LocalNewformFunction.lean:143-145` |
| 数论侧 | 同一 \(f\) 的读值 | `IsThetaFunO ψ S T f` | `LocalNewformFunction.lean:40-49` |

多项式侧不是函数，是格系数：\(\varphi\) 在 `Fin V.rank → Fin g` 上的取值。Fock 侧才是向量，而“它是多项式”这件事由算符条件表达，不由类型表达：`annih`／`crea` 是沿 θ-直线的方向导数组合

\[
\mathrm{annih}(z)f=\partial_{\theta,z}f+i\,\partial_{\theta,Jz}f,\qquad
\mathrm{IsFockVacAt}(f):=\ \forall z,\ \mathrm{annih}(z)f=0
\]

即“被消灭算符杀干净的最高权向量”。这一条是“多项式”在库里的唯一技术含义——**不是“f 是多项式函数”，而是“f 落在 Fock 最低权层”**。

数论侧的谓词是四条性质（`IsThetaFunO`）：

\[
f(\mathrm{ratW}\,\gamma+w)=\psi\big(-\mathrm{sympl}(\gamma,w)\big)f(w),\quad
\exists U\ \text{open},\ \mathrm{heisO}(u)f=f,\quad
\mathrm{Cont}\,f,\quad
\mathrm{smooth}
\]

第一条是准周期（格的自同构律），第二条是有限 level。注意：**这是“性质表”，不是“级数构造”**。库里没有“对 \(\Lambda\) 求和”这个对象，只有“满足这四条的 \(f\)”。

## §2 桥是定义，不是定理

`PerCEmb.lean:36-41` 一行把桥写死：

\[
\mathrm{Reads}(\theta,V,W,X,\mathrm{bas},\mathrm{idx},f,\varphi,x):=\ \mathrm{IsSB}\,\varphi\ \wedge\ \Big[\forall w,\ w|_{\mathrm{fin}}=0\Rightarrow f(w)=e^{-\frac{\pi}{2}\sum_b h_X(z_b,z_b)}\cdot \mathrm{thA}(\varphi,z)\Big]
\]

其中 \(z=\mathrm{zOf}(\theta,V,W,X,\mathrm{idx},x,w)\) 是把 Weil 平面点送到复矩阵的坐标映射，`thA` 是数论侧的 theta 值。读法只有一句：

> **在 fin-part = 0 的有理切片上，archimedean 向量的值 = Gauss 因子 × 数论 theta 值。**

所以“数论 theta”在库里是被**定义**出来的：“把 \(f\) 除掉 Gauss 因子之后剩下的东西”。这一步没有证明，只有 `:=`。Gauss 因子 \(e^{-\frac{\pi}{2}\sum_b h_X(z_b,z_b)}\) 是 archimedean 的 Schrödinger 核，`h_X` 是 Hermite 型；这一步把“解析对象”换成了“读出公式”。

这也正是 26 号 S3 段那句 \(\theta \to 1/2+\delta\) 能成立的原因：读出只依赖 Gauss 的指数衰减，不依赖任何 theta 级数的收敛性论证。

## §3 读出可逆：单射

读出若不可逆，桥就是弱不变量。库里有专门一条：

`adelicSchwartz_determined_by_schrodingerThetaValues`（`IsStdChar D ψ (-1)` 为唯一前提）：

\[
\forall \varphi,\varphi'\in \mathrm{schA},\quad
\big(\forall w,\ \Theta_\psi(w\varphi)=\Theta_\psi(w\varphi')\big)\Rightarrow \varphi=\varphi'
\]

即 Schrödinger theta 值唯一决定 Schwartz 函数。于是 §2 的读出是忠实的：\(\varphi\) 可以从 \(f\) 唯一读回，`Reads` 不是“取个平均”，是“取回原对象”。

## §4 theta 提升的动作 = 一条交换律

真正被称作“提升”的动作在这里：`weilDatum_split_place_reads_theta_classically`（证明体名 `AdTh.SplitClass.reads_om_split`）。设 `IsPair ψ θ V W χV χW om`，`IsVacO`（\(f\) 是真空），`Reads(…,f,φ,x)`，则对分位的对角元 \((h,1)\)：

\[
\mathrm{Reads}\Big(\theta,\ \mathrm{om}(h,1)f,\ \
\big(\chi_W(y)^{-1}\cdot \sqrt{\mathrm{index}(\Lambda_1\cap\Lambda'\mid\Lambda_1)}^{\,r}\big)\cdot \mathrm{projA}(\Lambda_1,L)\varphi,\ \ x\Big)
\]

拆开看三件事：

1. **左侧**：Weil 表示元素 \(\mathrm{om}(h,1)\) 把 \(f\) 搬走——这是“提升”的动力学部分。
2. **右侧系数**：\(\varphi\) 被换成 \(\mathrm{projA}(\Lambda_1,L)\varphi\) 再乘一个标量。标量是两部分之积：Hecke 特征 \(\chi_W(y)^{-1}\)，以及子格指数的平方根幂 \(\sqrt{\mathrm{index}(\Lambda_1\cap\Lambda'\mid\Lambda_1)}^{\,r}\)。
3. **结论**：读出仍然成立，且读出的对象就是被搬动、被投影、被乘标量的那个 \(\varphi\)。

所以“theta 提升”在机检层面的全部内容是：**Weil 表示作用与读出映射可交换，且交换时数论侧只乘一个显式标量。** 这是纯代数的，不需要 Poisson 求和，不需要函数方程，不需要收敛性。指数因子的出现是必要的：子格 \(\Lambda_1\cap\Lambda'\) 相对 \(\Lambda_1\) 的体积变化按 \(r\) 次幂进标量，这正是 Siegel 型 theta 在格变换下的显式变换规律。

## §5 Fock 那一头的构造：Φ 与度数匹配

多项式侧怎么进入 Schwartz 空间？`archimedean_theta_polynomial_lift_exists`：前提是三个 Prop —

\[
\mathrm{ActsLaws}\ \to\ \mathrm{DerEx}\ \to\ \mathrm{VacLine}\ \to\ \cdots
\]

结论是存在线性 \(\Phi:\mathrm{Tens}(P,Q,R,S)\to \mathrm{SInf}\)，带 framing 条件（\(\theta_w A=A\,Jm_{P,Q}\)、\(\theta_w C=C\,Jm_{R,S}\)、`IsFockMap ψ τ M.co A C Φ`），并满足

\[
\forall k,\qquad
\mathrm{fockDeg}(M,\psi,\tau,k)=\Phi\big(\mathrm{degLE}(P,Q,R,S,k)\big)
\]

即 k 次 Fock 层正好是“总次数 ≤ k”的多项式层在 Φ 下的像。**这一步是模型层，不含任何算术内容**：它只说“多项式空间被搬进了 Schwartz 空间，而且搬过去以后次数对得上”。三个前提 `ActsLaws`／`DerEx`／`VacLine` 分别是“群作用合法”“导数结构存在”“真空线存在”，都是性质，不是构造。

另有独立一条验证变换律：`vacuum_realRestriction_satisfies_standardThetaLaw`，结论是函数等式

\[
a_l(x)\cdot U(x)\,\mathrm{thY}(\sigma,\ldots,f,\delta)(Y)=\mathrm{thY}(\sigma,\ldots,f,\delta)(Y)
\]

即真空实限制满足标准 theta 律。这条是**函数相等**，比 §4 的读出更强一点，但它同样以 `IsVacO` 为入口。

## §6 承重在哪：不在定理，在结构字段

把上面五节拼起来，会看到一件不太舒服的事：**theta 段的“解析重量”几乎全是字段，不是定理。**

`IsVacuum`（`LocalNewformFunction.lean:214-221`）是五字段打包：

| 字段 | 内容 | 谁来供 |
| --- | --- | --- |
| `inf` | \(\theta\) 是无限位族 | 前提 |
| `theta` | `IsThetaFunO f`（准周期 + level + 连续 + 光滑） | 前提 |
| `lat` | `IsLatVac`：格不变 | 前提 |
| `fock` | `IsFockVacAt f`：\(\forall\tau\)、消灭算符杀净 | 前提 |
| `norm` | \(L^2\) 范数 \(=1\) | 前提 |

也就是说：**“多项式”与“数论 theta”的同一性，是靠把这两套性质塞进同一个 \(f\) 的结构里完成的**，不是靠一条等式证出来的。`IsVacO` 再补一条 `IsStdChar ψ (-1)`，构成下游唯一入口。

上一层 `IsWeilDatumO`（`:53-75`）更彻底，十一条字段里有四条是分析性质：

- `om_pres`：`om` 保持 `IsThetaFunO`（表示良定）
- `om_heis`：`om` 与 Heisenberg 作用交换
- `om_unit`：\(\int_{\mathcal F}\|\mathrm{om}\,p\,f\|^2=\int_{\mathcal F}\|f\|^2\)（**幺正性**）
- `om_split`：分位作用为标量 \(\times\) 特征（\(\exists r>0\)，对任意 Heisenberg 不变的泛函 \(\ell\) 成立）

幺正性是字段，不是定理。这正是 26 号“装饰壳 128/148”的机制在 theta 段的对应物：**前件带着全部解析内容，体内只做搬运。**

再看回执层：这些 `*Statement.lean` 的“证明”是一行转发

\[
\texttt{first | exact @ThKZFinSmall.zfin | exact ... | (intros; apply ...)}
\]

真正承重的是 `ThKZFinSmall`、`ThKContSmallAd`、`FockDegPf`、`AdTh.SplitClass` 这些对象，而它们本身多为不透明常量或结构提供者。于是“全程有证明体、无 sorry”这句话在 theta 段成立，但它量的是**搬运完整**，不是**解析内容被证**。

## §7 与 Siegel–Weil 的差别

把标准做法摆在一起对照，差别一眼可见。

**表 2　标准 Siegel–Weil 路线与本库路线**

| 环节 | 标准做法 | 本库做法 |
| --- | --- | --- |
| 多项式 → 函数 | Bargmann/Fock 变换，显式积分核 | 存在性 \(\Phi\) + 度数匹配，无积分核 |
| 函数 → 数论 theta | 格点求和，得级数 | `Reads` 定义：除 Gauss 读出系数 |
| 函数方程 | 由 Poisson 求和推出 | `IsThetaFunO.quasi` 字段 |
| 幺正性 | 由 Weil 表示构造 | `om_unit` 字段 |
| 逐点等价 | Schwartz 核定理 | theta 值单射（§3） |
| 尺度因子 | 由格体积比推出 | 显式写在 `reads_om_split` 的标量里 |

三点必须说清：

1. **它省掉的正是最贵的那一步。** Poisson 求和要证“求和 = 积分”，需要 Schwartz 空间的 Fourier 变换、格的和可积性、Gauss 核的显式公式；本库全部绕开，代价是把这些性质搬进字段。
2. **它没有省掉尺度因子。** 子格指数 \(\sqrt{\mathrm{index}}^{\,r}\) 与 \(\chi_W(y)^{-1}\) 是显式写出来的，说明作者知道 theta 在格变换下要变的量是什么，只是把“为什么变这个量”作为 `om_split` 的前提。
3. **这不等于错。** 接口式建法在形式化里是合法且常见的：它把“解析定理”换成“结构假设 + 搬运”，代价是下游结论全部条件化。问题是审计时必须把这笔账说清——**下游任何“theta 段已闭合”的说法，实际是“在 `IsVacO` 前提下闭合”**。

## §8 证据索引

| 结论 | 证据 | 位置 |
| --- | --- | --- |
| 读出是定义 | `def Reads` | `Definitions/Divisors/PerCEmb.lean:36-41` |
| 数论侧四性质 | `structure IsThetaFunO` | `IndefiniteReal/LocalNewformFunction.lean:40-49` |
| Weil 数据十一字段（含 `om_unit`、`om_split`） | `structure IsWeilDatumO` | 同上 `:53-75` |
| Fock 算符与真空 | `annih`、`crea`、`IsFockVacAt` | 同上 `:105-145` |
| 真空五字段 | `structure IsVacuum` | 同上 `:214-221` |
| 下游唯一入口 | `def IsVacO` | 同上 `:223-227` |
| 提升存在 + 度数匹配 | `archimedean_theta_polynomial_lift_exists` | `DivisorProofs/ArchimedeanThetaPolynomialLiftExistsStatement.lean` |
| 提升的动作 = 交换律 | `weilDatum_split_place_reads_theta_classically` | `DivisorProofs/WeilDatumSplitPlaceReadsThetaClassicallyStatement.lean` |
| 读出可逆 | `adelicSchwartz_determined_by_schrodingerThetaValues` | `DivisorProofs/AdelicSchwartzDeterminedBySchrodingerThetaValuesStatement.lean` |
| theta 律 | `vacuum_realRestriction_satisfies_standardThetaLaw` | `DivisorProofs/VacuumRealRestrictionSatisfiesStandardThetaLawStatement.lean` |

## §9 未逐行核的三处（留给复查）

诚实起见，本文有三处只核了用法、未核定义体：

1. `KFixIrr.degLE` 的定义体。库中多处 `degLE` 口径一致为“总次数 ≤ k”的指数集（`ProjectiveLattices/SubConstMemOrig.lean:102`、`ThetaLogCoordinates/.../FinsuppStepInduction.lean:464`），但 `KFixIrr` 侧我只核了它作为 \(\Phi\) 的定义域子空间这一用法。
2. `projA` 的定义体。仅从交换律式子读出其作用为“沿 \(\mathrm{tens}(\Lambda_1,L)\) 与 \(\Lambda_1\cap\Lambda'\) 的投影/限制”。
3. `thA` 的定义体。仅确认它出现在 `Reads` 右端、依赖 `(X, bas, idx, φ, x, z)`，未核其是否为显式格点和。

这三处若有出入，本文 §2、§4、§5 的表述需相应收窄；但 §6、§7 的结论（承重在字段、不在定理）不受影响，因为它只依赖结构字段清单。
