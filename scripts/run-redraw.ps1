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
$prompt = "Use the biocraft-redraw skill in strict vector mode. No embedded raster, external image, or pixel mosaic fallback. If any object cannot be reconstructed, mark the run incomplete. Inspect reference image at $inputFile. Call BioCraft MCP, compare candidate assets and rendered previews, iterate up to three times. Use scripts/embed_svg.py for mismatched icons, preserving geometry. Save intermediate previews and record each replacement, its provenance and unresolved differences in review.md. Save inventory.json, final.biocraft, final.png, final.svg and review.md inside $run. Never commit or upload the input. Report unresolved objects and actual tool failures."
Push-Location $root
try {
  $helpText = (& codex exec --help | Out-String)
  if ($helpText -notmatch '--image') { throw 'Installed Codex CLI lacks image attachment support' }
  & codex exec --sandbox workspace-write --image $inputFile $prompt
  if ($LASTEXITCODE -ne 0) { throw 'Codex execution failed' }
  foreach ($name in @('inventory.json','final.biocraft','final.png','final.svg','review.md')) {
    $file = Join-Path $run $name
    if (!(Test-Path -LiteralPath $file -PathType Leaf) -or (Get-Item -LiteralPath $file).Length -eq 0) { throw "Missing or empty output: $name" }
  }
  & python (Join-Path $root 'scripts/audit_strict_vector.py') (Join-Path $run 'final.svg') --report (Join-Path $run 'vector-audit.json')
  if ($LASTEXITCODE -ne 0) { throw 'Strict vector structural acceptance failed' }
  Write-Host "Structural vector gate passed: $run. Visual fidelity and desktop editability still require review."
} finally { Pop-Location }
