# BioCraft AI Redraw
Use the repository skill at .agents/skills/biocraft-redraw/SKILL.md for reference-image reconstruction.
Do not modify upstream BioCraft or the original reference. Keep unpublished figures local.
Before starting, verify the MCP server exposes search_icons, get_icon, render_figure and biocraft_guide. If the server or visual input is unavailable, stop and report the actual blocker.
Inspect the supplied bitmap, create a reviewed inventory, compare candidate previews, render a native project and inspect the output image. Iterate based on actual visual differences. Preserve scientific semantics. Do not equate a successful render with visual acceptance.
Store drafts and final files in a user-selected local output directory. Include asset credits and unresolved objects. Do not commit reference images or output files without explicit permission.
Run python -m unittest discover -s scripts -p 'test_*.py' -v after converter changes.
