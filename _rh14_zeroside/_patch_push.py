# -*- coding: utf-8 -*-
import io
P = r'C:\Users\shtcl\Doubao\chats\2026-09-05\Windows-RH-Lean-PC-3\push.ps1'
s = io.open(P, encoding='utf-8').read()
orig = s

# 1) 第 7 步排除 pari-win（109.8 MB 的 PARI 可执行文件，超 GitHub 上限）
old_xd = '/E /XD __pycache__ /XF'
new_xd = '/E /XD __pycache__ pari-win /XF'
if old_xd in s and 'XD __pycache__ pari-win' not in s:
    s = s.replace(old_xd, new_xd)
    print('patched: /XD pari-win')

# 2) push 之后必须检查退出码，否则失败也打印 completed
old_push = '''& $gitExe -C $repo push origin main

Write-Host "`n✅ Push completed!" -ForegroundColor Green'''
new_push = '''& $gitExe -C $repo push origin main
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "push FAILED (exit $LASTEXITCODE) -- 未推送到远端，勿当作已完成。" -ForegroundColor Red
    Write-Host "常见原因：单文件 >100 MB（GitHub 硬上限）、被杀软锁文件、SSH 认证失败。" -ForegroundColor Yellow
    exit 1
}

Write-Host "`n✅ Push completed!" -ForegroundColor Green'''
if old_push in s:
    s = s.replace(old_push, new_push)
    print('patched: push exit code check')
elif 'push FAILED (exit' in s:
    print('already patched: exit check')
else:
    print('WARN: push block not matched, 保持原样')

if s != orig:
    io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
    print('written:', P)
else:
    print('no change')