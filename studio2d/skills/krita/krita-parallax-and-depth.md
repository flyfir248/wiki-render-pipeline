# Krita parallax and depth

Sources: Krita 5.3 manual (transform masks, animation curves, render animation); `buffett2d/tools/compose2d.py` (our compositor).

## 1. What it does
Separates a shot into depth planes and moves a camera so near planes travel faster than far ones, with focus and atmosphere by depth.

## 2. Why it matters
Depth sells a painted world. V1's parallax worked; it was the only thing moving. In V2 it supports acted characters instead of replacing them.

## 3. Interface
Two routes:
- **Inside Krita**: one group per plane with a transform mask; key X/Y/scale per group with Bezier curves. Good for short shots and previews.
- **In the compositor** (preferred for finals): export each plane as PNG (or PNG sequence for animated planes) and set `depth`, `pos`, `blur` and camera keys in the shot manifest; it adds atmosphere and grade and prints density counts.

## 4. Tools and dockers
Layers (groups), Transform masks, Animation Curves, Render Animation; `compose2d.py`.

## 5. Workflow
1. Plan planes in the spec: FG (depth 1.4-1.8, blurred), HERO (1.0), MID (0.6-0.8), BG (0.3-0.5), SKY (0.1).
2. Paint each plane wide enough for its travel: travel_px = camera_travel x depth.
3. Paint overlaps behind occluding objects so nothing reveals a hole as planes slide.
4. Camera: motivated move, eased in and out (or constant if already moving), never the same move as the previous shot.
5. Depth cues: FG blur, BG haze (a light layer), smaller texture scale with distance, warmer near / cooler far.
6. Check first and last frames for edges, holes and density.

## 6. Shortcuts
See krita-transform-masks.md and krita-animation-curves.md.

## 7. Buffett example
Exercise E: 10 s lateral track along the 1940 street; FG lamp post and crate whip past (depth 1.6, blur 4); a car and
a cyclist cross in MID with their own motion; BG church and rooftops barely move; dust in the light.

## 8. Common mistakes
Planes too narrow (edge reveals); every plane the same speed; parallax on a single flat painting cut into strips with no overlaps; camera moves masking the absence of action.

## 9. Exercise
Exercise E (10 s multi-plane street).

## 10. Quality standard
No holes or edges revealed at any frame; speeds proportional to depth; density gate passes in first and last frames.
