# Lean 4 Windows toolchain fetch: small 8 MiB ranges, pool of 16 concurrent curl processes.
# Large ranges were throttled to a few KB/s; 16x8 MiB gives ~1.7 MB/s on this link.
$ErrorActionPreference = 'Continue'

$dir = 'C:\Users\35968\Desktop\hodge-research\lean'
$asset = 'https://github.com/leanprover/lean4/releases/download/v4.36.0/lean-4.36.0-windows.tar.zst'
$chunkSize = 8MB
$pool = 16

$head = curl.exe --ssl-no-revoke -sIL --max-time 60 $asset
$signed = ([regex]::Matches(($head -join "`n"), '(?im)^location:\s*(\S+)$') | Select-Object -Last 1).Groups[1].Value
$len = ([regex]::Matches(($head -join "`n"), '(?im)^content-length:\s*(\d+)') | Select-Object -Last 1).Groups[1].Value
if (-not $signed -or -not $len) { Write-Output 'NO_SIGNED_URL_OR_LENGTH'; exit 2 }
$size = [int64]$len
Write-Output "SIZE=$size POOL=$pool CHUNK=$chunkSize"

$chunks = @()
for ($s = [int64]0; $s -lt $size; $s += $chunkSize) {
  $chunks += , @($s, [math]::Min($s + $chunkSize - 1, $size - 1))
}
Write-Output "CHUNKS=$($chunks.Count)"

function Get-PartPath($i) { Join-Path $dir ('part-{0:D3}.bin' -f $i) }

function Invoke-ChunkBatch($indices) {
  $procs = @()
  foreach ($i in $indices) {
    $c = $chunks[$i]
    $p = Get-PartPath $i
    Remove-Item $p -Force -ErrorAction SilentlyContinue
    $procs += Start-Process -FilePath 'curl.exe' -NoNewWindow -PassThru -ArgumentList @(
      '--ssl-no-revoke', '-L', '-s', '--max-time', '600',
      '-r', "$($c[0])-$($c[1])", '-o', $p, $signed)
  }
  foreach ($p in $procs) { $p.WaitForExit(600000) | Out-Null }
}

$batches = [math]::Ceiling($chunks.Count / $pool)
for ($b = 0; $b -lt $batches; $b++) {
  $from = $b * $pool
  $to = [math]::Min($from + $pool - 1, $chunks.Count - 1)
  $indices = @()
  for ($i = $from; $i -le $to; $i++) { $indices += $i }
  Invoke-ChunkBatch $indices
  $bad = @()
  foreach ($i in $indices) {
    $expect = $chunks[$i][1] - $chunks[$i][0] + 1
    $p = Get-PartPath $i
    $got = if (Test-Path $p) { (Get-Item $p).Length } else { 0 }
    if ($got -ne $expect) { $bad += $i }
  }
  Write-Output "BATCH=$b done bad=$($bad.Count)"
  foreach ($i in $bad) {
    $c = $chunks[$i]
    $p = Get-PartPath $i
    Remove-Item $p -Force -ErrorAction SilentlyContinue
    curl.exe --ssl-no-revoke -L -s --max-time 600 -r "$($c[0])-$($c[1])" -o $p $signed
    $expect = $c[1] - $c[0] + 1
    $got = if (Test-Path $p) { (Get-Item $p).Length } else { 0 }
    Write-Output "RETRY chunk=$i got=$got expect=$expect"
    if ($got -ne $expect) { Write-Output 'CHUNK_FAILED'; exit 3 }
  }
}

$parts = Get-ChildItem $dir -Filter 'part-*.bin' | Sort-Object Name
$got = ($parts | Measure-Object -Property Length -Sum).Sum
Write-Output "GOT=$got EXPECT=$size"
if ($got -ne $size) { Write-Output 'SIZE_MISMATCH'; exit 4 }

$list = ($parts | ForEach-Object { $_.FullName }) -join '+'
$zst = Join-Path $dir 'lean-toolchain.tar.zst'
Remove-Item $zst -Force -ErrorAction SilentlyContinue
cmd /c "copy /b $list `"$zst`"" | Out-Null
Write-Output "COMBINED=$((Get-Item $zst).Length)"
$parts | Remove-Item -Force

$tar = Join-Path $dir 'lean-toolchain.tar'
Write-Output 'DECOMPRESSING'
python -c "import zstandard,sys; d=zstandard.ZstdDecompressor(); fi=open(sys.argv[1],'rb'); fo=open(sys.argv[2],'wb'); d.copy_stream(fi,fo); fo.close(); fi.close()" $zst $tar
Write-Output "PY_EXIT=$LASTEXITCODE"
if (-not (Test-Path $tar)) { Write-Output 'TAR_MISSING'; exit 5 }
Write-Output "TAR_BYTES=$((Get-Item $tar).Length)"
Remove-Item $zst -Force -ErrorAction SilentlyContinue

$tc = Join-Path $dir 'toolchain'
Remove-Item $tc -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path $tc | Out-Null
tar -xf $tar -C $tc
Write-Output "TAR_EXIT=$LASTEXITCODE"
Remove-Item $tar -Force -ErrorAction SilentlyContinue

$lean = Get-ChildItem $tc -Recurse -Filter 'lean.exe' | Select-Object -First 1
if (-not $lean) {
  Get-ChildItem $tc | ForEach-Object { $_.Name }
  Write-Output 'LEAN_NOT_FOUND'; exit 6
}
Write-Output "LEAN=$($lean.FullName)"
& $lean.FullName --version
& $lean.FullName (Join-Path $dir 'Hodge.lean')
Write-Output "LEAN_EXIT=$LASTEXITCODE"
