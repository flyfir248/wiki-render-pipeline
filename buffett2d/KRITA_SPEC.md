# krita2d — painting the Buffett film with Krita's brush engine

## Division of work
- **Cloud side** designs every layer as vector ops (`tools/record.py` format) from the character design (`tools/warren2.py`) and scene scripts (`tools/t*_art.py`), and writes `ops/<shot>/<layer>.ops.json`.
- **Laptop side (Krita 5.3.5)** paints each ops file with real brush presets through the autostart-plugin method (krita.exe --nosplash, plugin runs on windowCreated, exports, quits), and writes a transparent PNG of the same name (`<layer>.png`) next to it under `D:\BlenderWorkspace\01_PROJECTS\buffett2d\layers\<shot>\`.
- **Compositor** (`tools/compose2d.py`, numpy + OpenCV) animates the PNG layers from `shots/<shot>.json` (parallax camera, walkers, puppet frame swaps, blinks, dust, light shafts, leaves, birds, haze) and prints the five-layer density counts.

## Ops file format
`{"W": int, "H": int, "name": str, "objects": [names], "ops": [op, ...]}` — ops are in paint order (back to front). Every op has an integer `id`.
- `poly`: `pts` [[x,y],...] (already smoothed, closed), `col` "#RRGGBB", `alpha` 0–1, `grad` (strength of light-to-shadow value shift), `light` [lx,ly] (direction toward the light, screen space, y down), `streak` (bristle texture strength), `clip` (id of an earlier op whose shape clips this one, or null).
- `ellipse`: `c` [cx,cy], `r` [rx,ry], plus col/alpha/grad/light/clip as above.
- `stroke`: `pts` open polyline, `w0`→`w1` width in px along the stroke (taper), `col`, `alpha`, `clip`.
- `hatch`: `region` (op id, or {"rect":[x0,y0,x1,y1]}), `col`, `angle` degrees, `spacing` px, `width` px, `alpha`.

## Painting recipe (the look)
Target look = the two reference illustrations: modern editorial gouache illustration. Big flat colour shapes with only 2–3 values each; dry-brush, slightly broken edges; coloured-pencil hatching in shadows and on fabric (plaid lines on suits); warm paper grain; thin dark-brown line accents only on key contours (profile, jaw, glasses); warm sunlit highlights, blue-grey or teal shadows; backgrounds simpler and lighter than characters (aerial perspective); hair painted as a few big swept masses plus loose wispy single strokes.

Per op:
1. **Shape fills (`poly`, `ellipse`)** — select the shape (selection from the rasterised path, intersected with the `clip` op's shape if set). Inside the selection:
   a. Base coat: `fillStyle` flat fill in `col` (Krita fills are untextured, that's fine as an underlayer).
   b. Body strokes: 20–80 overlapping strokes (count scales with area) with a textured preset (Bristles-2/3, Dry Brushing, RGBA 02 Thickpaint for large areas; Bristles-1 Details for small areas), brush size ≈ 1/6 of the shape's short side, colour = `col` jittered ±4% value / ±2% hue, direction = along the shape's long axis or perpendicular to `light`, opacity 0.35–0.6.
   c. Light/shadow: if `grad` > 0, paint 10–30 more strokes on the side away from `light` in `col` darkened by `grad`×100% value and shifted cooler; and a few lighter warmer strokes on the lit side.
   d. If `streak` > 0, add long thin dry-brush strokes along the long axis (Dry Textured Creases / Dry Bristles) at `streak`×3 opacity.
   e. Deselect. Respect `alpha` with the layer/painting opacity.
2. **Strokes** — paint the polyline with paintLine segments, pressure tapering from w0 to w1 (normalise pressure to the max width; brush size = max(w0,w1)); preset: Pencil-2 for width < 3 px, Ink/Fineliner-like or Bristles-1 Details for 3–15 px, Bristles-2 above. Colour `col`, opacity `alpha`.
3. **Hatch** — inside the region selection, parallel Pencil-2 / Charcoal Pencil lines at `angle`, `spacing`, small random jitter and breaks, opacity `alpha`.
4. **Finish** — the cloud compositor adds paper grain and vignette; Krita output should stay clean RGBA (transparent background except the BG plate).

## Shots to paint first (style frames)
`ops/t3/*` (Oracle's office), then `ops/t2/*`, `ops/t1/*`. Each shot's hero has frame variants (`hero0..3`, `kid0..1`) for blinks and actions; paint all of them identically except for what differs.
