<#
Windows-RH-Lean-PC3 one-click push script (全面版 2026-11-23)
Run under repository root directory
流程：① 同步外部产出（C:\proj2、chats\2026-10-16）到仓库内镜像 → ② git add/commit/push
远端：git@github.com:liuxudong8/Windows-RH-Lean-PC3.git（PC2 已冻结，不再写入）
#>

$repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$today = Get-Date -Format "yyyy-MM-dd"

# git 可执行文件定位（本机 PATH 里没有 git）
$gitExe = "C:\Program Files\Git\cmd\git.exe"
if (-not (Test-Path -LiteralPath $gitExe)) {
    $cmd = Get-Command git -ErrorAction SilentlyContinue
    if ($cmd) { $gitExe = $cmd.Source }
    else { Write-Host "git not found, abort." -ForegroundColor Red; exit 1 }
}

# 远端守卫：只允许推 PC3，防止误写历史仓库 PC2
$expectedRemote = "git@github.com:liuxudong8/Windows-RH-Lean-PC3.git"
$originUrl = & $gitExe -C $repo remote get-url origin 2>$null
if ($originUrl -ne $expectedRemote) {
    Write-Host "origin = '$originUrl', 应为 '$expectedRemote'，已中止。" -ForegroundColor Red
    exit 1
}

Write-Host "===== 1/5 Sync external artifacts into repo =====" -ForegroundColor Cyan

# 1) QRH Lean 项目源 → 仓库 QRH\<today> 快照（同日更新；历史快照保留不覆盖）
$qrhDst = Join-Path $repo "QRH\$today"
New-Item -ItemType Directory -Force -Path $qrhDst | Out-Null
Copy-Item -Path "C:\proj2\QRH\*" -Destination $qrhDst -Recurse -Force

# 1b) A5CharQ5 Lean 项目源 → 仓库 A5CharQ5\<today> 快照（同日更新；历史快照保留不覆盖）
$a5Dst = Join-Path $repo "A5CharQ5\$today"
New-Item -ItemType Directory -Force -Path $a5Dst | Out-Null
Copy-Item -Path "C:\proj2\A5CharQ5\*" -Destination $a5Dst -Recurse -Force
if (Test-Path -LiteralPath "C:\proj2\A5CharQ5.lean") { Copy-Item -LiteralPath "C:\proj2\A5CharQ5.lean" -Destination $a5Dst -Force }

# 2) C:\proj2 根新产出（编译证据/脚本/探针）→ 仓库根
$proj2Files = @(
  "QRH.lean","migrate_khat.py",
  "Dbg_Probe.lean","Dbg_Probe2.lean","Dbg_Probe3.lean",
  "dbg_probe.txt","dbg_probe2.txt","dbg_probe3.txt",
  "dbg_khat.txt","dbg_stage3.txt",
  "main_precise.txt","stage3_precise.txt","build_qrh_precise.txt",
  "build_main_s71.txt","build_qrh_s71.txt",
  "build_qrh_full_khat.txt","build_qrh_full_khat2.txt",
  "build_stage3.txt","build_stage3_core.txt","build_core_olean.txt"
)
foreach ($f in $proj2Files) {
    $s = Join-Path "C:\proj2" $f
    if (Test-Path -LiteralPath $s) { Copy-Item -LiteralPath $s -Destination $repo -Force }
}

# 3) d1 文档最新全目录 → 仓库 document\（robocopy /E 增量，退出码 0-7 为成功）
& "C:\Windows\System32\robocopy.exe" "C:\Users\shtcl\Doubao\chats\2026-10-16\document" (Join-Path $repo "document") /E /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { Write-Host "robocopy document FAILED ($LASTEXITCODE)" -ForegroundColor Red; exit 1 }

# 4) 数值件全目录 → 仓库 new-chat\
& "C:\Windows\System32\robocopy.exe" "C:\Users\shtcl\Doubao\chats\2026-10-16\new-chat" (Join-Path $repo "new-chat") /E /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { Write-Host "robocopy new-chat FAILED ($LASTEXITCODE)" -ForegroundColor Red; exit 1 }

# 5) C:\proj2\archive 过程快照 → 仓库 archive\
& "C:\Windows\System32\robocopy.exe" "C:\proj2\archive" (Join-Path $repo "archive") /E /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { Write-Host "robocopy archive FAILED ($LASTEXITCODE)" -ForegroundColor Red; exit 1 }

# 6) C:\proj2\BSD Lean 项目源 → 仓库 BSD\（robocopy /E 增量，不删历史）
#    为什么补这一步：原脚本同步 QRH / A5CharQ5 / OrderPreservingBijection / archive，
#    唯独漏了 BSD\，导致 BSD 侧的 Lean 改动只能手工拷进仓库，跑脚本会静默漏推。
#    /XD .lake _tmp_doc：构建产物与渲染临时目录不入库；
#    /XF build_*.txt *.err *.out：日志/错误转储不入库。
$bsdSrc = "C:\proj2\BSD"
if (Test-Path -LiteralPath $bsdSrc) {
    & "C:\Windows\System32\robocopy.exe" $bsdSrc (Join-Path $repo "BSD") /E /XD .lake _tmp_doc /XF "build_*.txt" "*.err" "*.out" /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { Write-Host "robocopy BSD FAILED ($LASTEXITCODE)" -ForegroundColor Red; exit 1 }
    Write-Host ("  BSD: 本地 {0} 个 .lean / {1} 个文件 → 仓库 BSD\" -f (Get-ChildItem $bsdSrc -Filter *.lean -Recurse).Count, (Get-ChildItem $bsdSrc -Recurse -File).Count)
} else {
    Write-Host "  ⚠ 源目录 BSD 不存在，跳过" -ForegroundColor Yellow
}

# 7) C:\proj2\_rh14_zeroside 零点侧文档与探针 → 仓库 _rh14_zeroside\（robocopy /E 增量，不删历史）
#    为什么补这一步：01–36 号文档、三个 M1 探针（kappa / divisibility / etatower / jsep）
#    与其 png/json 只在本机，脚本会静默漏推。
#    /XD __pycache__：Python 缓存不入库；
#    /XF ~$* *.pkl _rowsrc_frontier.json _main_closure.txt _rowsrc_closure.txt：
#    Word 锁文件、pickle 索引与三份可再生的闭包转储（合计约 130 MB）不入库。
#    2026-12-14 追加：本目录下 21,510 个文件里有 20,715 个是 PARI/GP 批量跑的瞬时产物
#    （.gp 7405 / .out 6924 / .err 5998 / .res 377 / .log 11，占文件数 96.3%），
#    逐批入 git 会把每次 commit 推到两万文件量级。按扩展名整体排除。
#    这里刻意不用一条 "_*" 通配：那会连带清掉 _20_appendix.md、_20_draft.md（正文草稿）、
#    420 个 _*.py（可复跑脚本）与 2 个 _*.pdf，这些是要留的。保留：_*.py/_*.md/_*.txt/_*.json/_*.png。
$rh14Src = "C:\proj2\_rh14_zeroside"
if (Test-Path -LiteralPath $rh14Src) {
    & "C:\Windows\System32\robocopy.exe" $rh14Src (Join-Path $repo "_rh14_zeroside") /E /XD __pycache__ pari-win /XF "~`$*" "*.pkl" "_rowsrc_frontier.json" "_main_closure.txt" "_rowsrc_closure.txt" "_*.gp" "_*.out" "_*.err" "_*.res" "_*.log" /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { Write-Host "robocopy _rh14_zeroside FAILED ($LASTEXITCODE)" -ForegroundColor Red; exit 1 }
    Write-Host ("  _rh14_zeroside: {0} 个文件 → 仓库 _rh14_zeroside\" -f (Get-ChildItem $rh14Src -Recurse -File).Count)
} else {
    Write-Host "  ⚠ 源目录 _rh14_zeroside 不存在，跳过" -ForegroundColor Yellow
}

Write-Host "`n===== 2/5 Check local changes =====" -ForegroundColor Cyan
$changes = & $gitExe -C $repo status --porcelain
if ([string]::IsNullOrWhiteSpace($changes)) {
    Write-Host "No changes detected, exit." -ForegroundColor Yellow
    exit
}

$commitMsg = $env:PUSH_MSG
if ([string]::IsNullOrWhiteSpace($commitMsg)) {
    $commitMsg = "sync: lean source & docs & numerics $today"
}

Write-Host "`n=== 3/5 git add all ===" -ForegroundColor Cyan
& $gitExe -C $repo add .

Write-Host "`n=== 4/5 git commit ===" -ForegroundColor Cyan
& $gitExe -C $repo commit -m "$commitMsg"

Write-Host "`n=== 5/5 git push origin main ===" -ForegroundColor Cyan
& $gitExe -C $repo push origin main
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "push FAILED (exit $LASTEXITCODE) -- 未推送到远端，勿当作已完成。" -ForegroundColor Red
    Write-Host "常见原因：单文件 >100 MB（GitHub 硬上限）、被杀软锁文件、SSH 认证失败。" -ForegroundColor Yellow
    exit 1
}

Write-Host "`n✅ Push completed!" -ForegroundColor Green
$lastHash = & $gitExe -C $repo rev-parse --short HEAD
Write-Host "Commit hash: $lastHash"
Write-Host "Actions URL: https://github.com/liuxudong8/Windows-RH-Lean-PC3/actions`n"
