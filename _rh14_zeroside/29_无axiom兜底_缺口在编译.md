# 第 3 层：无 axiom 兜底，缺口在编译

## 可满足性之后的闭包审计（接 28 号之后）

28 号把强度位置从两个大谓词下移到少数几条分析引理，并留下一个待办：那些引理的证明体是否最终落到 `axiom`。本篇就是那一层的审计结果。

结论先摆出来：**没有 axiom 兜底。** 全库 175,206 个 `.lean` 里，八类“假设入口”（`axiom`、`constant`、`opaque`、`unsafe`、`partial`、`implemented_by`／`@[extern]`、`sorry`、`admit`）除了 2 个非命题级的 `partial def`，其余全为 0。但要说清这个“0”是什么等级：

> **它是文本级结论，不是内核级结论。** 因为库里 99.7% 的模块没有编译产物，`#print axioms` 打不出来。

换句话说，第 3 层没有查出 axiom 兜底，却查出了一件更基础的事：**兜底缺口不在公理，在编译。**

## §1 静态扫描：八类入口，逐个数

扫描对象 `F:\F\BSD_GRH_RH\RH_14\lean\src`，175,206 个 `.lean`。

**表 1　假设入口扫描**

| 入口 | 作用 | 命中 |
| --- | --- | --- |
| `axiom` 声明 | 直接引入公理 | 0 |
| `constant` 声明 | 同上，旧写法 | 0 |
| `opaque` 声明 | 有值不给证明体 | 0 |
| `unsafe` 定义 | 绕过内核的类型检查 | 0 |
| `partial def` | 允许不保证终止 | 2（`CutCptCopy.lean:41`、`OwnStruct.lean:18`，返回类型均不在 `Prop`，见下） |
| `implemented_by`／`@[extern]` | 编译期替换实现 | 0 |
| `sorry` | 留下未证洞，展开即 `sorryAx` | 0 |
| `admit` | 同上 | 0 |
| `native_decide` | 引入 `Lean.ofReduceBool` 信任 | 0 |

另外两类“看起来像入口、实际不是”的，也一并数清：

- `run_tac` 共 32 处、16 个文件，是 `revertAll` 式元编程薄壳，产出的项仍过内核，不构成公理入口，但属于不透明的证明构造，可读性差；
- 全库出现 `axiom` 这个词形共 89 次、36 个文件，逐条看过：全部是 `#print axioms` 探针（`CheckAlpha.lean`、`CheckMBind.lean`、`CheckMOrder.lean`、`CheckMStar*.lean`、`CheckMStarPi*.lean`）、`section axioms`（`StatementTA.lean:66-90`），以及 `AxiomsAgree`／`AxiomsFromSystems`／`ax_closure` 这类**谓词名**——没有一处是声明。

两处 `partial def` 本轮逐一读过定义体，都不在命题级：

- `CutCptCopy.lean:41`：`partial def go (env : Environment) (n : Name) (st : NameSet × NameSet × Array Name) : NameSet × NameSet × Array Name`，是环境依赖的污点遍历器，`proposals` 取 `getUsedConstants` 递归下降，产出 `Name` 序列；
- `OwnStruct.lean:18`：`partial def copyAt (probe : Bool) (e tgt : Expr) (path : String) (fuel : Nat) : StateT (Array String) MetaM Expr`，是 `Expr` 重写器，带 fuel 截断，越界时把路径记进状态。

两者返回类型都落在 `Type`（`Name` 序列、`Expr`）而不在 `Prop`；`partial` 走 `partialFixpoint` 的计算路径，本来也不能充当定理的证明项。所以这一项不构成公理入口，也不构成证明逃逸。

值得注意的是那批 `Check*.lean`：库里自己就留了 `#print axioms` 探针，说明作者对 $\alpha$ 与 $m^\*$ 那几条做过闭包检查。链上的三条主引理反而不在探针名单里。

## §2 动态检查：为什么现在打不出来

`#print axioms` 要跑，得先有目标模块的 `.olean`。现状是：

**表 2　编译产物盘点**

| 项 | 数值 |
| --- | --- |
| 全库 `.lean` | 175,206 |
| `RH_14` 的 `.olean` | 571（约 0.33%） |
| 已建库 | BuildAid 5、CompanionTheory 11、Lemmata 19、GroundTheory 26、ReciprocityTheory 47、Development 166、Formalism 297 |
| 未建库 | `PositivityTheory`、`GroundTheoryFields`、`Supplements`、`Main`（lib 目录里没有输出） |
| 工具链 `v4.33.1` | 已安装（`.elan\toolchains` 有） |
| mathlib pin `0df444a` | 已检出，8,312 个 olean |

链上三个目标模块的直接 import 缺口：

**表 3　三条链的 import 就绪度**

| 模块 | 直接 import 数 | 缺 olean |
| --- | --- | --- |
| `Formalism/.../IndefiniteReal/LocalNewformFunction.lean` | 2 | 2 |
| `…/AdelicLatticeProofs/MapFinNeg.lean` | 13 | 12 |
| `…/DivisorProofs/ExistsWeilDatumOfSplittingCharacters.lean` | 5 | 4 |

三条链的第一层 import 就断在缺 olean 上。要打 `#print axioms`，必须先编出它们的依赖锥——按 `lakefile.toml` 的 11 个 lean_lib 与 `maxHeartbeats = 4000000` 的设定，那是上千个模块、数小时到数十小时的量级，而且已知第一层就有真错（18 号：`RowSrc` 闭包 66k 的第一层 5 处）。

所以本轮不做动态，不是因为麻烦，是因为**做了也只会得到“缺模块”而不是“公理清单”**。

## §3 这个“0”能推到哪一步

把话说准。静态 0 能支持三个结论：

1. **没有命名公理。** 不存在“把某条分析命题声明成 `axiom` 再消费”的路径。28 号 §6 列的那几条待核引理，即使它们证得不对，也不会是 axiom，只能是错证明或 `sorry`——而 `sorry` 也是 0。
2. **没有信任逃逸。** `native_decide` 与 `implemented_by`／`@[extern]` 都为 0，所以不存在“用编译器的算术代替内核证明”的路径。
3. **没有 opaque 洗白。** 这是最容易漏的一类：值写在定义里，证明体不给。此类为 0。

它**不能**支持的一条：**“这些定理真的被证明了”。** 没有 olean，就没有内核签发的收据。源码里没有 `sorry` 只说明文本里没写 `sorry`，不说明每个 `by` 块都能过。库自己那 571 个 olean 也是任意子集（`Formalism` 297、`Development` 166 分散在各目录），不是按拓扑序前缀编下来的，说明历次编译都在中途断掉。

这里正好有一段可用的历史记录：`F:\F\BSD_GRH_RH\RH_14_Audit.md`（2026-11-21）做过同一套静态全扫，结论同样是 0，并注明“本机不具备动态条件，未伪造结论”；同一文档引用了外部独立编译的说法（Andrew Sutherland 报“仅三条标准公理”）。这条外部证据只能替**他们的顶点定理**背书，不能替我们从 28 号追下来的那几条具体引理背书。

## §4 裁定与下一步

**第 3 层裁定：无 axiom 兜底。** 28 号 §6 的八到十项待核引理，其风险形态因此可以排除“被声明为公理”这一种，收窄为两种：证明写错、或压根没编过。

要把文本级升级为内核级，只有一条路：

1. 按 pin 编出依赖锥：`lake build` 目标改成链上三条模块（`LocalNewformFunction`、`MapFinNeg`、`ExistsWeilDatumOfSplittingCharacters`），而不是 `Main`；
2. 编过之后建探针文件，逐条打

```text
#print axioms GlobalTheory.VacuumO.vacExists
#print axioms GlobalTheory.T.exists_normalise_meanSquare_of_cocompact'
#print axioms GlobalTheory.WeilExist.exists_isWeilDatumO
#print axioms GlobalTheory.WeilProduct.exists_weilDatum_etaTilde
#print axioms GlobalTheory.T.exists_isFinWeil
#print axioms GlobalTheory.WeilChange.exists_weilDatum_twist
```

3. 判读标准：输出只含 `propext`、`Classical.choice`、`Quot.sound` 即干净；出现 `sorryAx` 说明洞在深层；出现任何自定义名字，说明扫描漏了声明。

**第 4 层（真正剩下的那一层）**：攻击面已经从“公理”转到“定义空转”。`Nonempty`／`Hyps` 一类结构的字段是否被恒真值供货，比有没有 axiom 更难查，也更值得查。这一层开工前，得先把 §2 的编译缺口填上，否则所有“存在性”都只是文本宣告。

## §5 证据索引

**表 4　本篇引用的位置**

| 主题 | 位置 |
| --- | --- |
| 库 pin 与库结构 | `RH_14\lean\lean-toolchain`（`v4.33.1`）、`lakefile.toml:1-62` |
| 编出/未编出的库 | `RH_14\lean\.lake\build\lib\lean\` 顶层目录 |
| mathlib pin | `.lake\packages\mathlib` HEAD `0df444a`，8,312 olean |
| 静态 0 的历史记录 | `F:\F\BSD_GRH_RH\RH_14_Audit.md:82-103` |
| 库内自备探针 | `src\CheckAlpha.lean`、`CheckMBind.lean`、`CheckMOrder.lean`、`CheckMStar*.lean`、`CheckMStarPi*.lean` |
| `partial def` 两处 | `Formalism\...\HermitianCurvatureProofs\CutCptCopy.lean`、`Formalism\...\NumberFieldFamilies\OwnStruct.lean` |
| `section axioms` | `Formalism\HermitianCurvature\StatementTA.lean:66-90` |
| 第一层真错记录 | 本系列 18 号《RowSrc 闭包 66k 第一层就有 5 处真错》 |
| 顶层从未编译 | 本系列 17 号《顶层从未编译》 |
