# Krita illustration (from thumbnail to finished frame)

Sources: Krita 5.3 manual (layers, brushes, assistants, reference images tool); STYLE_BIBLE.md.

## 1. What it does
A repeatable order of work for one finished painted frame (a style frame, a key pose on its background, a thumbnail image).

## 2. Why it matters
Painting in the right order (composition, values, colour, form, edges, detail) is what makes an image read at
thumbnail size and still reward a close look. V1 skipped straight to "detail on shapes".

## 3. Interface
- New document: File > New, 1920x1080 (or wider for camera moves), 300 is unnecessary, 72-150 dpi is fine for video.
- Reference images: Reference Images tool (since 4.1; the old docker was removed in 4.0): Add Reference Image, **Paste as Reference Image (Ctrl+Shift+R)**, Opacity, Saturation, Embed or Link; View > Show Reference Images to hide.
- Layers docker: groups per plane (FG, HERO, MID, BG), blending modes, **inherit alpha** and **Quick Clipping Group (Ctrl+Shift+G)** for painting inside a shape (see krita-character-design.md).
- Perspective: Assistant tool (save/load `.paintingassistant` sets; Limit assistant to area since 5.3).
- Canvas: mirror **M** to check drawing errors.

## 4. Tools and dockers
Freehand Brush, Assistant tool, Reference Images tool, Transform (Ctrl+T), Layers, Advanced Color Selector, Palette docker (load the chapter palette).

## 5. Workflow
1. **Thumbnails**: 4-6 tiny compositions in greyscale at 192x108 on one canvas; pick one.
2. **Value block-in**: 3-4 greys, big shapes, per plane group; check by zooming out.
3. **Colour**: a Color-mode layer over the greys, or repaint in colour with the chapter palette.
4. **Form**: light and shadow planes per object; cast shadows consistent with the key light.
5. **Edges**: lost-and-found pass.
6. **Detail**: only in the focal area and on story objects; reduce detail with distance.
7. **Atmosphere**: a light-colour layer in Screen or Normal at low opacity over distant planes.
8. **Mirror check** (M) and squint check; Incremental Backup.
9. Keep planes on separate layers for animation and parallax.

## 6. Shortcuts (verified 5.3.5)
Mirror canvas **M**; Paste as Reference Image **Ctrl+Shift+R**; Quick Clipping Group **Ctrl+Shift+G**; Add Paint Layer **Insert**; Merge Down **Ctrl+E**; Duplicate layer **Ctrl+J**; Transform **Ctrl+T**; Incremental version **Ctrl+Alt+S**.

## 7. Buffett example
Stage 1 deliverable: elderly Warren in his Kiewit Plaza office at low sun. Thumbnail picks a 3/4 seated pose with the
window behind (rim light), Cherry Coke and the annual report as story props, books in BG, chair arm and lamp in FG.

## 8. Common mistakes
Detailing before values work; everything at the same detail level; background contrast competing with the face; painting everything on one layer.

## 9. Exercise
Stage 1: the elderly portrait and the 1940 Omaha street plate, each with thumbnails, value study and final.

## 10. Quality standard
Reads in under a second at 320 px wide; three value groups visible; focal point has the highest contrast; passes QC section A/C and the side-by-side with the references.
