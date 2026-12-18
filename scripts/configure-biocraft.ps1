param([Parameter(Mandatory=$true)][string]$BioCraftExe)
$ErrorActionPreference = 'Stop'
$exe = (Resolve-Path -LiteralPath $BioCraftExe).Path
if (-not (Test-Path -LiteralPath $exe -PathType Leaf)) { throw 'BioCraft executable not found' }
if (-not (Get-Command codex -ErrorAction SilentlyContinue)) { throw 'Install Codex CLI first' }
& $exe guide
if ($LASTEXITCODE -ne 0) { throw 'BioCraft guide failed' }
& codex mcp add biocraft -- $exe mcp
if ($LASTEXITCODE -ne 0) { throw 'MCP registration failed; inspect existing configuration' }
& codex mcp list
if ($LASTEXITCODE -ne 0) { throw 'MCP listing failed' }
Write-Host 'Registration complete. Restart Codex and verify actual tool calls before redrawing.'
