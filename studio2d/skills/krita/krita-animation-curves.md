# Krita animation curves

Sources: Krita 5.3 manual, *Animation Curves Docker*, *Animation with Krita* (transform-mask section).

## 1. What it does
Animates numeric ("scalar") properties over time and shows them as editable curves. Layer **opacity** can be
animated directly (Krita 5+); **position, rotation, scale and shear** need a transform mask (see krita-transform-masks.md).

## 2. Why it matters
Smooth moves (a character sliding through a street, a slow fade, a sign swinging) without redrawing. Easing (slow in /
slow out) is set here, which is what makes motion feel physical instead of linear.

## 3. Interface
Open with **Settings > Dockers > Animation Curves** (also in the Animation workspace).
- Toolbar left: transport, frame counter, preview controls, add/remove scalar keyframe, interpolation buttons, tangent mode, value box, zoom-to-channel / zoom-to-curve.
- Interpolation: **Bezier** (handles shown as hollow circles, drag to shape the ease), **Linear**, **Constant** (jumps; useful for snapping on twos).
- Channels list (eye = show/hide; Shift+click eye = solo; right-click = Reset Channel(s)).
- Graph: time on X, value on Y. Click = select key, drag = move, double-click = all keys at that time, Alt+double-click = all keys of a channel, Space+left-drag = pan, Space+right-drag = zoom.
- Scalar keyframes show as diamonds in the timeline.

## 4. Tools and dockers
Animation Curves, Animation Timeline, Layers docker (opacity slider), Transform tool with a transform mask selected.

## 5. Workflow
Opacity fade: select layer > go to start frame > add scalar keyframe > go to end frame > add keyframe > change the
Layers docker opacity > play. The value written is for the active frame.
Move/scale: select the transform mask > add keyframe > transform on canvas (Transform tool, confirm with Enter) >
go to another frame > transform again > set the curve to Bezier and shape the handles for ease in/out.
Curves recompute every frame, so caching is slower; keep curve-heavy shots short.

## 6. Shortcuts
`add_scalar_keyframes` / `remove_scalar_keyframe` have no default key in 5.3.5. Studio profile: add scalar keyframes **Ctrl+Alt+K**. Transform tool **Ctrl+T** (default).

## 7. Buffett example
Shot 1 of Exercise F: a 1940 car crosses behind Warren. The car group gets a transform mask with X keyed at frames 0
and 120, Bezier with a gentle ease-out only (it is already moving when the shot starts), plus a constant-interpolation
2-frame wheel-drawing swap on the wheel layer.

## 8. Common mistakes
- Linear interpolation on organic moves (robotic).
- Keying on the paint layer instead of the transform mask (no position channel appears).
- Easing both ends of a move that should already be in motion when the shot starts.

## 9. Exercise
A swinging shop sign: transform mask rotation keyed at -6, +5, -4, +3, 0 degrees with decreasing amplitude and Bezier ease, 48 frames.

## 10. Quality standard
No linear motion on anything organic; velocity graph (curve slope) has no sudden kinks except at intended impacts.
