# Krita character design

Sources: STYLE_BIBLE.md, buffett2d/docs/character_bible.md; Krita 5.3 manual (layers, clone layers, transform tool).

## 1. What it does
Designs a character that is recognisable, appealing, period-correct and buildable for animation (layer-separated).

## 2. Why it matters
The critique's first request: "create an actual character model sheet before drawing another scene". Every later
drawing copies this design.

## 3. Interface
- Paint layers per part inside a group per view: `head`, `hair`, `brows`, `eyes`, `mouth`, `torso`, `arm_L/R`, `hand_L/R`, `legs`, `props`.
- **Inherit alpha** (alpha icon in the Layers docker; action "Toggle layer alpha inheritance") makes a layer paint only where the layers below it in the group have pixels — use for shading inside a shape. **Quick Clipping Group (Ctrl+Shift+G)** builds that setup. **Preserve Alpha** (lock alpha) paints only on existing pixels of the same layer.
- Clone layers (right-click > Set Copy From to change source) keep a live copy, e.g. a recoloured version for age variants or a silhouette check with a filter mask.

## 4. Tools and dockers
Freehand Brush, Transform (mirror/flip to check), Layers, Reference Images tool (period photos for reference only), Palette docker.

## 5. Workflow
1. Research sheet: period clothes, hairstyle, 6-10 photo references (reference, not tracing).
2. Silhouette thumbnails: 10 small black shapes; pick the most readable.
3. Gesture and construction drawing: line of action, head/ribcage/pelvis masses, limb lengths in heads.
4. Face design: write the constant features (from the character bible) beside the drawing and check each.
5. Colour and light test in the chapter palette.
6. Separate into layers with joint overlap (paint behind the sleeve, the neck under the collar).
7. Submit for approval with a side-by-side against the references.

## 6. Shortcuts (verified 5.3.5)
Quick Clipping Group **Ctrl+Shift+G**; Duplicate layer **Ctrl+J**; Move layer up/down **Ctrl+PgUp / Ctrl+PgDown**; layer properties **F3**; mirror canvas **M**. Inherit alpha and preserve alpha have no default key; studio profile **Ctrl+Alt+A** / **Ctrl+Alt+Shift+A**.

## 7. Buffett example
Child Warren (10): head 1/5.2 of height, big low-set ears, cowlick, rolled sleeves, knickers, scuffed shoes. Acting
traits: counts on fingers, bounces on toes. Doris gets her own face (bob, rounder jaw), not Warren's.

## 8. Common mistakes
Designing in one 3/4 view only; mitten hands; supporting cast sharing the lead's face; no joint overlap (cannot animate).

## 9. Exercise
Design Doris (12) and a 1940 grocer from silhouette to colour, layer-separated.

## 10. Quality standard
Silhouette reads filled black; the constant-feature checklist passes; parts separable for animation; owner approval.
