# Downloads MathJax 3 tex-svg.js (about 2.1 MB) into notes/assets/.
# md2pdf.py needs it to render formulas as vector SVG inside the PDFs.
$ErrorActionPreference = "Stop"
$dir = Join-Path $PSScriptRoot "assets"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$out = Join-Path $dir "tex-svg.js"
if (Test-Path $out) {
    "already present: {0:N0} bytes" -f (Get-Item $out).Length
    return
}
Invoke-WebRequest -Uri "https://unpkg.com/mathjax@3/es5/tex-svg.js" -OutFile $out -UseBasicParsing
"downloaded: {0:N0} bytes" -f (Get-Item $out).Length
