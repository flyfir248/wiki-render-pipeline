# Krita character consistency

Sources: Krita 5.3 manual (Reference Images tool, file layers, clone layers); templates/character_sheet.md.

## 1. What it does
Keeps every drawing of a character on model across shots, ages and artists (or image-model generations).

## 2. Why it matters
The critique asks for recognisable characters across scenes and reusable assets rather than regenerating. With
option A (image-model keys) this is the hardest problem, so it gets its own process.

## 3. Interface
- **Reference Images tool**: put the approved model sheet on every shot canvas (Embed for portability, Link to keep it updated; Load Set / Save Set to reuse the arrangement).
- **File layers**: reference an external approved PNG (e.g. a turnaround) that updates when the file changes; cannot be painted on; transform with a transform mask; can't show animation; keep relative paths intact.
- **Clone layers** for reusing an approved head across frames.

## 4. Tools and dockers
Reference Images tool, Layers (file and clone layers), Transform tool, Onion skin (for frame-to-frame).

## 5. Workflow
1. Approved package per character and age in `characters/<name>/<age>/`: turnaround (front, 3/4, side, back), expression sheet, mouth set, hand sheet, pose sheet, colour chart with hex values, height chart.
2. Every shot `.kra` loads the package as a reference set (Save Set once, Load Set per shot).
3. Before final paint, overlay the drawing on the turnaround at 50% opacity (file layer + transform mask to match scale) and check the constant features.
4. For image-model keys (option A): always attach the sheet for that age, use the locked prompt block, generate several, choose the one closest to the sheet, then repaint deviations in Krita (ears, nose, brows first).
5. Log any approved change to the design in the character's `CHANGELOG.md` so later shots follow it.

## 6. Shortcuts (verified)
Paste as Reference Image **Ctrl+Shift+R**; Delete selected reference image **Del** (Reference tool); Shift+click to multi-select references.

## 7. Buffett example
The five Warren ages share: long oval head, low big ears, long nose with rounded tip, high thick brows, lopsided
smile (his left), side part on his left. The age chart sits beside every shot as a reference set.

## 8. Common mistakes
Correcting a drift in one shot without logging it; trusting memory instead of the sheet; letting colours drift (sample from the colour chart only).

## 9. Exercise
Draw child Warren in five new poses; overlay each on the turnaround and score the constant features.

## 10. Quality standard
A viewer shown random frames from different shots identifies the same person and age every time; colour samples match the chart within a small tolerance.
