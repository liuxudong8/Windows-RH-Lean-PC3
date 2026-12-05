# 编译覆盖缺口，不是编译失败

## `lake build BSD` 编的是同名模块，不是整个 lib（34 号，接 33 号）

33 号 §4 留了一条：`BSD.SelmerDescent` 与 `BSD.TwoDescent` 没有 olean，报错是 `object file ... does not exist`。查完了，**不是编不过，是从来没被编过**。根因是一处名字同形的坑：`lake build BSD` 解析到的是模块 `BSD`（即根文件 `C:\proj2\BSD.lean`），而不是 `[[lean_lib]] name = "BSD"` 的全部模块。于是只有那 6 条 import 的依赖闭包被编译，目录里另外 8 个旁支模块从未进过任何目标。

- **8 个旁支模块全部单独编通**（含 `SelmerDescent` 17s、`TwoDescent` 3321 jobs），无一处类型错误。
- 已把这 8 个 import 全数并入 `BSD.lean`：闭包 16 → 24 模块，olean 17 → 25，全库 3488 jobs 通过。
- 三个"红"探针（`_check_selmer_descent`、`_check_2a_ax`、`_check_2b_ax`）现在全部 `EXIT=0`。

## §1 诊断链

**表 1　五步排除**

| 判据 | 结果 | 推论 |
| --- | --- | --- |
| 源文件在不在 | 在（5,062 B / 15,595 B） | 不是文件丢失 |
| olean 在不在 | 不在 | 从未产出 |
| `lake build BSD` | 成功 3479 jobs | 目标集里没有它们 |
| `lake build BSD.SelmerDescent` | 成功，17s | **能编**，所以不是编译失败 |
| `C:\proj2\BSD.lean` | 只有 6 条 import | 闭包 = 16 模块，旁支不在内 |

## §2 根因：名字同形

`lake build BSD` 有两种解析可能：lib `BSD`，或模块 `BSD`。因为包根下有 `BSD.lean`，lake 解析到了后者。于是命令表面上"编译整个 BSD 库成功"，实际只编了那一个聚合模块的依赖闭包。

这与 31 号那次探针债同源：**"全绿"的口径由目标集决定，不由目录决定。** 目录里有 95 个 `.lean`，任一时刻被目标覆盖的只是其中一部分。

## §3 补法

把 8 个旁支模块并入聚合模块 `C:\proj2\BSD.lean`：

**表 2　并入的 8 个模块与实测**

| 模块 | 单独编译 | 说明 |
| --- | --- | --- |
| `BSD.SelmerDescent` | 通过（17s） | 正合列 `0 → Sel(E) → Sel(E/K) → Sel(E⁵)` 挂账 |
| `BSD.TwoDescent` | 通过（3321 jobs） | 37a1 的 2-下降结构化升级，`import BSD.Main` |
| `BSD.ExclusionReduction` | 通过 | — |
| `BSD.LeibnizThird` | 通过 | — |
| `BSD.LPrime43` | 通过 | — |
| `BSD.LSeries5_43` | 通过 | — |
| `BSD.aE_table_43` | 通过 | 数表 |
| `BSD.aE5_table_43` | 通过 | 数表 |

并入后 `lake build BSD` = 3488 jobs，olean 25 个；目录里未编的只剩 70 个以下划线开头的探针/回执文件——它们本就该逐条 `lake env lean` 单独跑，不进 lib。

## §4 复测

**表 3　三个原"红"探针**

| 探针 | 改前 | 改后 |
| --- | --- | --- |
| `_check_selmer_descent` | `object file does not exist` | `EXIT=0`，回执含 `sha_finite_EK_of_selmer_descent` 的闭包 |
| `_check_2a_ax` | 同上 | `EXIT=0`，`P7_eq_add` 闭包仅三条逻辑公理 |
| `_check_2b_ax` | 同上 | `EXIT=0`，`Eprime_two_torsion_trivial` 亦仅三条逻辑公理 |

## §5 口径：探针红分三类

这次值得固化成一条判据。以后看到探针红，先分类再动手：

1. **olean 缺失** — 报 `object file ... does not exist`。原因在覆盖缺口，与代码无关。
2. **名字过期** — 报 `Unknown constant`。原因在命名空间/改名（31 号那次：`BSD.Main.*` 实为 `BSD.*`）。
3. **类型错** — 报具体的 `type mismatch` / `unsolved goals`。这才是真错。

33 号把那三个归为"探针债"，当时判断对了一半：确实是债，但债的性质是第 1 类，不是第 3 类。

## §6 未核

70 个探针仍无任何目标覆盖，靠人工逐条跑；是否给它们建一个 `lean_lib probe`（或 `lake script`）使其纳入常态构建，未定。另外 `lake build BSD` 名称同形这件事本身没有更稳的写法验证过（`lake build @BSD` 或 `lake build +BSD` 是否等价），未核。

**表 4　证据索引**

| 主题 | 位置 |
| --- | --- |
| 聚合模块现状 | `C:\proj2\BSD.lean`（14 条 import） |
| lib 声明 | `lakefile.toml` 的 `[[lean_lib]] name = "BSD"` |
| 两个旁支源 | `BSD\SelmerDescent.lean`、`BSD\TwoDescent.lean` |
| 汇编日志 | `C:\proj2\build_c2.txt`、`build_twodescent.txt` |
| 上一轮 | 本系列 33 号 §3、§4 |
| 探针债的另一类 | 本系列 31 号 §7 第 2 条 |
