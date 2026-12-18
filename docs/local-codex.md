# Local Codex integration (initial setup, not yet validated on Windows)
Install BioCraft from its official repository and verify the executable with its guide command. Install Codex CLI using its official instructions. In your local Codex configuration, add:
```toml
[mcp_servers.biocraft]
command = "D:/BioCraft/biocraft.exe"
args = ["mcp"]
```
Replace the executable path with the real installation path. If necessary configure BIOCRAFT_LIBRARY to the actual library directory. Restart Codex and verify MCP tools are visible. Open this repository as the working directory. The repository-local skill is in .agents/skills/biocraft-redraw.
Provide a local PNG path to a vision-capable Codex session and request: Use biocraft-redraw to reconstruct this reference as editable BioCraft objects. Inspect candidate assets and every render; save intermediate versions and the final native project, PNG, SVG and attribution report. Report unresolved objects and do not claim visual acceptance without inspection.
The GitHub Actions tests exercise BioCraft independently; they do not authenticate or run a Codex vision session. Local Codex availability and image support must be verified separately. Never put credentials or unpublished research images into this public repository.
