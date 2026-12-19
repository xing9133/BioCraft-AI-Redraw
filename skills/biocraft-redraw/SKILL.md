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

## Hybrid reconstruction (required for mismatched assets)
- Inspect the attached bitmap and record object bounding boxes, orientation, palette, topology and uncertainty. Do not infer hidden details as observed facts.
- Compare candidate previews visually. Choose native primitives for text, connectors and simple geometry; use library icons only when visually appropriate. Record the reason for each choice.
- For a mismatched organelle, draw a self-contained original SVG with a viewBox and no scripts, raster images, external resources or style attributes. Save each SVG separately. Do not use unlicensed assets.
- Render a baseline native document via MCP. Identify the exact top-level icon ID in the saved JSON, then use scripts/embed_svg.py to replace its asset. Preserve other objects. If no suitable placeholder exists, report the limitation rather than silently dropping the object.
- Render the modified native document via MCP, inspect the actual PNG alongside the reference, and compare each object region. Retain baseline and iteration previews. Revert replacements that worsen appearance or scientific meaning.
- Export final PNG, SVG and native document; record source provenance, unresolved objects, actual tool failures and desktop editability not tested. Never claim a score without evidence.

## Multi-engine routing and acceptance (Stage 4.R7)
- Keep reference data local. Import optional AutoFigure-Edit boxlib.json with scripts/import_boxlib.py as unverified detection proposals, not masks. Confirm each object and its boundaries visually. Do not require SAM3 or upload images to a segmentation service without explicit permission.
- For an isolated transparent PNG component with verified boundaries, use scripts/trace_component.py with polygon and spline candidates. Install optional dependencies only with user authorization. Preserve the original crop and compare both candidates on the actual target background. Reject residual neighboring objects, lost topology, or opaque backgrounds.
- Normalize traced SVG with ElementTree using register_namespace('', 'http://www.w3.org/2000/svg'); preserve existing viewBox, or derive it from verified crop dimensions if absent. Validate via embed_svg.py. Compare against a visually matched BioCraft library icon and, when appropriate, original SVG redraw. Choose by scientific fidelity first, visual fidelity second, then complexity. Do not use pixel MAE alone.
- Use scripts/compare_render.py with the original inventory to identify high-error regions. Do not modify approved unrelated objects. Keep baseline and candidate renders. Record engine, parameters, provenance, selection reason and unresolved defects per object.
- Keep actual experimental images as raster data, not reconstructed scientific evidence. For optional PPTX, use super-img2ppt only if installed and its scene format is available; verify actual native objects and render. Do not claim automatic BioCraft-to-PPT conversion exists.
- Final acceptance requires an actual image-attached Codex run, actual MCP calls, visual comparison, and independent-object modification. If any is unavailable, mark the run incomplete.

## Strict vector default and bounded rework
Strict vector is the default for illustration reconstruction. Never embed raster as a fallback. If actual experimental images are present, preserve them only in explicitly requested mixed mode; never invent measured data.
Run scripts/plan_reconstruction.py inventory.json route-plan.json. Review classifications before executing routes. Record each actual candidate and evidence in reviews.json keyed by object ID; each entry includes engine, artifact, structure_ok, visual_ok, science_ok, editable_ok. Do not mark any field true without evidence.
Run scripts/rework_plan.py route-plan.json reviews.json next-steps.json after each round. Preserve locked objects and their artifacts; retry only failed objects, up to three attempts. Blocked objects prevent complete acceptance.
Run scripts/audit_strict_vector.py final.svg --report vector-audit.json and scripts/diagnose_vector_quality.py final.svg --report quality-diagnostics.json. For suspect regions use scripts/render_vector_zoom.py final.svg zoom-output --roi X Y W H (normalized bounds). Inspect actual previews; heuristics are not a visual certificate. Report unavailable tools and incomplete reviews. A planner result alone is not proof of editability or successful reconstruction.
