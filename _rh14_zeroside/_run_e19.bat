@echo off
cd /d "C:\proj2\_rh14_zeroside"
"C:\Program Files (x86)\Pari64-2-19-1\gp.exe" -q "_e19_p11.gp" > "_e19_p11.res" 2> "_e19_p11.err"
echo done_p11>> _e19_progress.txt
"C:\Program Files (x86)\Pari64-2-19-1\gp.exe" -q "_e19_p13.gp" > "_e19_p13.res" 2> "_e19_p13.err"
echo done_p13>> _e19_progress.txt
"C:\Program Files (x86)\Pari64-2-19-1\gp.exe" -q "_e19_p17.gp" > "_e19_p17.res" 2> "_e19_p17.err"
echo done_p17>> _e19_progress.txt
