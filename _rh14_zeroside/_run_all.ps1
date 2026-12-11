$gp = 'C:\Program Files (x86)\Pari64-2-19-1\gp.exe'
foreach ($p in 11,13,17) {
  $f = Join-Path 'C:\proj2\_rh14_zeroside' ('_e19_p' + $p + '.gp')
  $o = Join-Path 'C:\proj2\_rh14_zeroside' ('_e19_p' + $p + '.res')
  $s = 'default(parisize,4G); default(parisizemax,24G); E=ellinit([0,-1,1,-120,-2183]); print(ellpadicL(E,' + $p + ',2,0)); quit'
  Set-Content -Path $f -Value $s -Encoding ASCII
  & $gp -q $f > $o 2>$o.err
  Add-Content -Path (Join-Path 'C:\proj2\_rh14_zeroside' '_e19_progress.txt') -Value ('done p' + $p)
}
