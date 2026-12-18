# BioCraft AI Redraw — verification workspace

This repository tests the **unmodified upstream BioCraft MCP implementation**, starting with a reproducible smoke test before attempting automatic PNG redrawing.

## First actual cloud test

[GitHub Actions: BioCraft MCP smoke test](https://github.com/xing9133/BioCraft-AI-Redraw/actions/workflows/mcp-test.yml)

The workflow checks out `vinc395/BioCraft`, compiles the original Rust application, obtains the upstream icon library, and sends actual JSON-RPC requests to `biocraft mcp`.

The assertions cover:

1. MCP `initialize` handshake.
2. `tools/list` discovery.
3. `search_icons` on “mitochondria”.
4. `list_categories`.
5. `render_figure` to create a flowchart, a native editable `.biocraft` file, and PNG.
6. Re-export of the editable file as SVG.

**Important:** A committed workflow is not a passed test. Check the Actions run and its job logs. The downloadable `mcp-smoke-results` artifact holds outputs and protocol responses on completion. Upstream commit is recorded for reproducibility.

## Acceptance gates

- **Gate A – MCP:** real process started, valid tool replies, no tool errors, and nonempty editable, PNG, and SVG files.
- **Gate B – Scientific figure:** correct shapes, text, arrows, actual biomedical icons, source licensing.
- **Gate C – Redraw:** reconstruct a provided bitmap into editable independent objects, record mismatches, and improve via iterative refinement.
- **Gate D – Export:** verify all objects in BioCraft and the output formats remain edit-friendly. SVG editability must be measured rather than inferred from file extension.

No claim of autonomous redrawing is made until Gate C is demonstrated. No paid AI models are required for Gate A.

## Sources

- [BioCraft upstream](https://github.com/vinc395/BioCraft)
- [BioCraft agent guide](https://github.com/vinc395/BioCraft/blob/main/app/src/guide.md)
- [MCP implementation](https://github.com/vinc395/BioCraft/blob/main/app/src/agent.rs)
