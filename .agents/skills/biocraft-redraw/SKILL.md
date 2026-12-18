---
name: biocraft-redraw
description: Reconstruct a supplied scientific bitmap as editable BioCraft objects using visual inspection, MCP asset search, and iterative render review. Never claim pixel-perfect reconstruction without evidence.
---

# Reference-driven scientific redraw

## Inputs
A reference PNG/JPEG, desired output directory, and optional journal size. Do not upload unpublished references to public repositories. Work locally when references are confidential.

## Procedure
1. Inspect the actual reference image using the agent's vision capability. Record canvas aspect ratio, panels, compartment boundaries, labels, arrows, colors, and an object inventory with normalized bounding boxes. Preserve scientific relationships; mark illegible text or ambiguous arrows rather than inventing them.
2. Call biocraft_guide. Use search_icons with multiple synonyms per biological object, limit 12, license nosa. Review returned contact sheets visually. Prefer consistent style, but do not sacrifice reference similarity just to use one pack.
3. Call get_icon for shortlisted IDs. Compare thumbnails, proportions, labels, slots, raster parts and license. Choose by visual similarity, not search rank. Record rejected alternatives and reasons. If no adequate match exists, flag for local SVG reconstruction; never silently substitute a different organelle.
4. Convert normalized coordinates into millimeters preserving aspect ratio. Use independent text, arrows, lines, shapes, and icons. Use groups only for meaningful composite objects. Use native brush patterns for appropriate biological structures. Preserve arrow direction and inhibition semantics.
5. Call render_figure with the figure spec, explicit save and out paths, and preview enabled. Inspect the actual preview alongside the reference. Correct layout, color, scale, overlaps and asset choice. Repeat up to three iterations initially; keep each version. Never assert that a preview was inspected if it was not accessible.
6. Export final PNG and SVG from the saved native document, with licence_report true. Provide the .biocraft file, figure spec, previews, selected assets and licensing report.
7. Assess layout (20), asset similarity (20), visual style (15), scientific fidelity (15), editability (15), colors (10), labels and connectors (5). Scores require actual visual review; do not fabricate scores. Inspect native object structure and perform an independent-object modification test. A score below 80 or a critical scientific error blocks acceptance.

## Limitations
This skill requires a vision-capable agent and a running BioCraft MCP server. It is not a standalone bitmap parser. If a required tool or visual input is unavailable, report the blocker. Never treat a successful render as visual acceptance.
