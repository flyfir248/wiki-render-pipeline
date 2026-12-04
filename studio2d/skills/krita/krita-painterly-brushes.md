# Krita painterly brushes

Sources: Krita 5.3 manual, *Brush Engines*, *Pixel*, *Color Smudge*, *Bristle* engines, *Texture* brush settings,
*Blending Modes*; preset names from the installed 5.3.5 (`presets.txt`).

## 1. What it does
Chooses and tunes Krita brushes so paint mixes, shows direction and edge variety like gouache or oil, instead of
flat fills with noise on top.

## 2. Why it matters
V1 filled shapes then added textured strokes inside a selection, so every edge was the polygon's edge. The look of
the references comes from how paint is laid and blended.

## 3. Interface
- Brush Presets docker (or the brush preset button in the toolbar) to pick; Brush Editor (**F5**, "Show Brush Editor", verified in the 5.3.5 action file) to tune.
- **Pixel engine**: stamps dabs; options include Opacity and Flow, Size, Spacing, Softness, Rotation, Scatter, Source, Mix, Texture, Masked Brush.
- **Color Smudge engine**: mixes by **Smearing** (copies the paint under the previous dab; impasto/oil feel; low spacing ~0.05) or **Dulling** (fills the dab with the colour underneath first; softer). **Color Rate** = how much foreground colour enters; **Smudge Radius** (Dulling); **Smear Alpha** for thick opaque build-up; **Paint Thickness** (5.0) height-map behaviour; **Overlay** = sample all layers (off by default; on only if you won't edit layers below).
- **Bristle engine**: Scale, Random Offset, Shear, Density, Ink Depletion, Soak Ink (manual calls it a bit buggy), weighted saturation.
- **Texture**: Pattern, Scale, offsets; Texturing mode **Lightness Map** simulates paper/canvas; Multiply soft, Subtract harsher; Strength; Soft Texturing (5.3).
- Manual warning: smudge brushes on an empty transparent layer give less than full opacity; lay a base colour first.

## 4. Tools and dockers
Freehand Brush tool, Brush Presets, Brush Editor, Advanced Color Selector, Layers docker (blending modes).
Verified installed presets we use:
| Purpose | Preset |
|---|---|
| Block-in, big shapes | `b) Basic-5 Size Opacity`, `m) RGBA 02 Thickpaint` |
| Opaque gouache blending | `i) Wet Paint`, `i) Wet Paint Details`, `i) Wet Bristles` |
| Soft blending | `k) Blender Basic`, `k) Blender Textured Soft`, `i) Wet Textured Soft` |
| Dry brush on fabric, wood | `g) Dry Brushing`, `g) Dry Bristles`, `f) Bristles-2 Flat Rough` |
| Hatching, pencil accents | `c) Pencil-2`, `h) Charcoal Pencil Thin` |
| Line accents | `d) Ink-2 Fineliner`, `d) Ink-7 Brush Rough` |
| Paper / texture finish | `j) Watercolor Texture`, `y) Texture Noise` (sparingly) |
| Shading on a layer | `l) Adjust Multiply`, `l) Adjust Lighten` |

## 5. Workflow (one form, e.g. a cheek)
1. Base colour with Basic-5 Size Opacity, painted (not filled) so the edge varies.
2. Shadow shape in a cooler, darker colour with Wet Paint; pull the boundary with a Blender where the form turns, leave it crisp where it meets the background.
3. Light plane with a warmer colour, small strokes following the form.
4. Edge pass: soften turns, sharpen contrasts, lost-and-found edges along the contour.
5. Texture last and light: Dry Brushing on fabric and wood only; never on skin.
6. Layer modes for global passes: Multiply for shadow glazes, Screen/Add for light, Color for tint. Change the active brush's mode with **Alt+Shift+M** (Multiply), **Alt+Shift+S** (Screen), **Alt+Shift+O** (Overlay), **Alt+Shift+C** (Color), **Alt+Shift+N** (Normal) (verified 5.3.5).

## 6. Shortcuts (verified 5.3.5 / manual)
Colour pick **Ctrl + left-click** (manual); mirror canvas **M**; rotate canvas Ctrl+[ / Ctrl+] (or 4 / 6), reset 5; zoom + / -;
pan Space+drag; blending-mode keys above; next/previous blending mode **Alt+Shift++ / Alt+Shift+-**.

## 7. Buffett example
Young Warren's suit: base `#6E6A62`, shadow side glazed with Adjust Multiply, folds at the elbow with Wet Paint, a few
Dry Brushing strokes along the fold direction, plaid hatching with Pencil-2 at low opacity only on the lit side.

## 8. Common mistakes
- Using texture to hide unresolved shapes.
- Smudging on an empty layer (washed-out paint).
- Uniform soft edges everywhere (airbrushed look) or uniform hard edges (cut-out look).
- Textured brushes on skin (V1: reads as stubble).

## 9. Exercise
Paint a sphere, a cylinder and a folded cloth in the chapter-1 palette with only Basic-5, Wet Paint and Blender Basic; then the same objects at 1940 period scale (a Coke bottle, a cap, a shirt sleeve).

## 10. Quality standard
At 100% zoom, edges vary in hardness; at 25% the forms read in three values; no area relies on texture for detail.
