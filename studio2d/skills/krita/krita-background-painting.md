# Krita background painting

Sources: Krita 5.3 manual (Assistant tool, layers, brushes); style skill section 3A (five-layer dressing plan, density gate).

## 1. What it does
Paints period environments as separate depth planes, dense enough to pass the channel's density gate and built for
camera movement.

## 2. Why it matters
The critique: environments lack depth and richness; geometric. The style skill makes environment density mandatory.

## 3. Interface
- **Assistant tool**: add vanishing point / perspective / two-point assistants by choosing a type and clicking the canvas; Save/Load `.paintingassistant` sets; Global Color; Limit assistant to area (5.3). Brush strokes snap when assistant snapping is on in the brush tool options (verify the checkbox in the app).
- Layer groups per plane: `BG_sky`, `BG_far`, `BG_buildings`, `MID_street`, `MID_life`, `FG_frame`.
- Canvas wider than the frame: width = 1920 + camera travel x (1 / layer depth factor) + margin.

## 4. Tools and dockers
Assistant tool, Freehand Brush (Basic-5, Wet Paint, Dry Brushing), Transform (perspective mode), Reference Images tool, Layers.

## 5. Workflow
1. **Dressing plan** (mandatory, written in the shot spec before painting): location and year; FG, HERO zone, MID, BG objects by name; atmosphere systems; who moves where.
2. Perspective: horizon at the camera's eye height; place assistants; save the set with the shot.
3. Value block-in per plane, far planes lighter and lower contrast (aerial perspective).
4. Paint big shapes, then the life of the place: signs (blank), awnings, windows with interiors, ground texture (paving joints, puddles, leaves).
5. Paint MID props and people on separate layers if they move.
6. Light pass: one key direction; cast shadows across the ground.
7. Export planes as PNGs; run the compositor stills and `wbt_frame_qc.py` (painted calibration: empty <= 25%, largest patch <= 8%).

## 6. Shortcuts (verified 5.3.5)
Transform **Ctrl+T**; Add Paint Layer **Insert**; mirror **M**; Activate next/previous layer **PgUp / PgDown**.

## 7. Buffett example
Omaha 1940 grocery street (Exercise E): BG — brick two-storey blocks, church steeple, telephone poles, elms, skyline
haze; MID — grocery with striped awning and Coke cooler, barber pole, parked 1937 sedan, bench with a man reading,
fruit crates, two women shopping, delivery bicycle, newsstand; FG — lamp post, the corner of a crate, a hedge; ATMO —
dust in low sun, leaves, pigeons.

## 8. Common mistakes
Painting the BG at the same contrast as the hero; empty pavements and skies; perspective drifting between layers; text painted into signs.

## 9. Exercise
Exercise E plate: 2600x1080 street with five planes, passing the density gate in first and last camera frames.

## 10. Quality standard
Counts meet 3A for the shot size; empty-space gate passes; the place and year are identifiable without a caption.
