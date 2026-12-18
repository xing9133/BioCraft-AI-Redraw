param([Parameter(Mandatory=$true)][string]$Reference)
$ErrorActionPreference = 'Stop'
$ref = (Resolve-Path -LiteralPath $Reference).Path
if ([IO.Path]::GetExtension($ref) -notin @('.png','.jpg','.jpeg')) { throw 'Expected PNG or JPEG' }
if (-not (Get-Command codex -ErrorAction SilentlyContinue)) { throw 'Codex CLI required' }
$root = Split-Path $PSScriptRoot -Parent
$run = Join-Path $root ('local-runs/' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $run -Force | Out-Null
$inputFile = Join-Path $run ('reference' + [IO.Path]::GetExtension($ref))
Copy-Item -LiteralPath $ref -Destination $inputFile
$prompt = "Use the biocraft-redraw skill. Inspect reference image at $inputFile. Call BioCraft MCP, compare candidate assets and rendered previews, iterate up to three times. Save inventory.json, final.biocraft, final.png, final.svg and review.md inside $run. Never commit or upload the input. Report unresolved objects and actual tool failures."
Push-Location $root
try {
  & codex exec --sandbox workspace-write $prompt
  if ($LASTEXITCODE -ne 0) { throw 'Codex execution failed' }
  foreach ($name in @('inventory.json','final.biocraft','final.png','final.svg','review.md')) {
    $file = Join-Path $run $name
    if (!(Test-Path -LiteralPath $file -PathType Leaf) -or (Get-Item -LiteralPath $file).Length -eq 0) { throw "Missing or empty output: $name" }
  }
  Write-Host "Output files present: $run. Visual acceptance requires review."
} finally { Pop-Location }
