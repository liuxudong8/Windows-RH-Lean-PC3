r"""PARI/GP 可执行文件定位：环境变量 → PATH → 报错退出。

原来 38 个探针脚本各自硬编码
    GP = r'C:\Program Files (x86)\Pari64-2-19-1\gp.exe'
换一台机器就全部失效。统一到这里，只用三段：

    1. 环境变量  GP 或 PARI_GP      —— 显式指定，优先级最高
    2. PATH 上的 gp / gp.exe        —— 系统安装或 conda 装的
    3. 都没有 → 带指引的错误信息，退出码 2

为什么不在这三段里加"猜常见安装目录"：这批脚本对 PARI 版本敏感
（2.19 的 ellpadicL 只收 ellinit 对象、不收方程向量），默默挑一个
别的版本会让数值对不上却不报错。宁可让它停下。

用法：
    from pari_gp import find_gp
    GP = find_gp()

PowerShell 里临时指定：
    $env:GP = "C:\\Program Files (x86)\\Pari64-2-19-1\\gp.exe"
cmd 里：
    set GP=C:\\Program Files (x86)\\Pari64-2-19-1\\gp.exe
"""

from __future__ import annotations

import os
import shutil
import sys

__all__ = ["find_gp", "probe_version"]

_HINT = """\
找不到 PARI/GP 的 gp 可执行文件。

按顺序试过：
  1. 环境变量 GP / PARI_GP  —— 未设置或指向不存在的路径
  2. PATH 上的 gp / gp.exe  —— 没有

请二选一：

  (a) 设置环境变量（本项目标定过 PARI 2.19.1，建议用这个版本）

      PowerShell:  $env:GP = "{win}"
      cmd:         set GP={win}
      bash:        export GP=/usr/bin/gp

  (b) 把 gp 放进 PATH，然后重开一个终端

装 PARI/GP：https://pari.math.u-bordeaux.fr/download.html
"""


def find_gp(verbose: bool = False) -> str:
    """返回 gp 可执行文件的绝对路径；找不到则打印指引并退出（码 2）。

    环境变量设了但指向不存在的文件时**直接报错**，不回退到 PATH：
    静默换一个 PARI 版本会让数值静默出错。
    """
    # ── 1. 环境变量 ──────────────────────────────────────────────
    for var in ("GP", "PARI_GP"):
        val = os.environ.get(var)
        if not val:
            continue
        val = os.path.expanduser(val.strip().strip('"'))
        if os.path.isfile(val):
            if verbose:
                sys.stderr.write(f"[pari_gp] {var} = {val}\n")
            return val
        found = shutil.which(val)
        if found:
            if verbose:
                sys.stderr.write(f"[pari_gp] {var} = {found}\n")
            return found
        sys.stderr.write(
            f"错误：环境变量 {var} 指向的 gp 不存在：\n    {val}\n"
            f"要么修正它，要么清掉它让程序去找 PATH 上的 gp。\n"
        )
        raise SystemExit(2)

    # ── 2. PATH ──────────────────────────────────────────────────
    for name in ("gp", "gp.exe"):
        found = shutil.which(name)
        if found:
            if verbose:
                sys.stderr.write(f"[pari_gp] PATH 命中 {found}\n")
            return found

    # ── 3. 报错退出 ──────────────────────────────────────────────
    sys.stderr.write(_HINT.format(win=r"C:\Program Files (x86)\Pari64-2-19-1\gp.exe"))
    raise SystemExit(2)


def probe_version(gp: str | None = None) -> str:
    """跑一次 gp 读版本号，便于脚本把 PARI 版本记进输出（可选）。"""
    import subprocess

    gp = gp or find_gp()
    try:
        out = subprocess.run(
            [gp, "-q", "-f"], input="print(version())", capture_output=True,
            text=True, timeout=60,
        )
    except Exception as exc:  # noqa: BLE001
        return f"<probe failed: {exc}>"
    for line in (out.stdout or "").splitlines():
        line = line.strip()
        if line.startswith("["):
            return line
    return (out.stdout or "").strip() or "<empty>"


if __name__ == "__main__":
    p = find_gp(verbose=True)
    print(f"gp = {p}")
    print(f"version = {probe_version(p)}")
