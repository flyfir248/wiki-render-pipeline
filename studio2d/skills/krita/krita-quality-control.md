# Krita quality control

Sources: QUALITY_CONTROL.md; Krita 5.3 manual (onion skin, mirror canvas, timeline playback, memory advice).

## 1. What it does
Checks art and animation inside Krita before anything is rendered, so faults are fixed at the source.

## 2. Why it matters
"A successful render is not necessarily a visually successful render" (workspace rules). Krita's own tools catch
drawing errors, popping and timing problems faster than a compositor render on a hot laptop.

## 3. Interface and checks
- **Mirror canvas (M)**: flipped view exposes drawing and symmetry errors.
- **Zoom out / small view**: silhouette and value read at thumbnail size.
- **Greyscale check**: a temporary layer filled white in Color (or Saturation) blending mode on top shows values only; delete after.
- **Onion skin**: popping, arcs, volume.
- **Keys-only playback**: select only blue-labelled keys' frames, or temporarily hide breakdown/inbetween layers, to judge storytelling.
- **Playback at speed** with audio; preview controls let you drop frames for real-time playback on a slow machine.
- **Memory**: click the resolution label in the status bar for the memory bar (manual); keep it from filling.
- **Reference overlay**: the model sheet via the Reference Images tool at 50% opacity.

## 4. Tools and dockers
Layers, Onion Skin, Timeline, Reference Images tool, Overview docker (thumbnail view).

## 5. Workflow
Art: model check > silhouette > values > light direction > edges > density (for BGs).
Animation: keys-only > timing at speed > arcs (onion skin) > popping > secondary > sync with audio.
Write findings to `qc/<shot>.md` using QUALITY_CONTROL.md sections A-C; fix, re-check, then render.

## 6. Shortcuts (verified 5.3.5)
Mirror canvas **M**; mirror around cursor **Alt+M**; show canvas only **Tab**; zoom + / -.

## 7. Buffett example
Exercise C review: mirror check catches the left hand's thumb on the wrong side in f36; onion skin shows the coin
growing between f40 and f42; keys-only playback shows the pause reads. Fixed before rendering.

## 8. Common mistakes
Judging only at 100% zoom; reviewing stills instead of motion; skipping the mute test; approving because the render finished.

## 9. Exercise
Review a V1 shot (e.g. s2_3) with this checklist and write the QC note: it should fail B1/B2 and C8, which calibrates the reviewer.

## 10. Quality standard
Every shot has a `qc/<shot>.md` with all lines filled before render; no hard FAIL ships.
