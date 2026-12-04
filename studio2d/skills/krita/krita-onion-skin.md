# Krita onion skin

Sources: Krita 5.3 manual, *Onion Skin Docker* and *Animation with Krita*.

## 1. What it does
Shows previous and next drawings as tinted overlays on the current frame so a new drawing can be placed between them.

## 2. Why it matters
Inbetweens, arcs and volume consistency depend on seeing neighbouring drawings. Without onion skin, drawings pop
(features jump, hands change size) — the "unnatural" feel the critique describes.

## 3. Interface
- Toggle per layer: the lightbulb icon on an animated layer (the timeline shows onion-skin icons once a layer is animated); the onion-skins button in the timeline toolbar opens the docker.
- Docker: master opacity slider and the zero-offset button; top row toggles individual offsets (-n ... +n); per-offset opacity sliders; **Tint** (100% = coloured silhouette, ~50% keeps some original colour); Previous and Next colours (default red for previous, green for next).
- Since 4.2, onion skins are disabled on layers whose default pixel is fully opaque (e.g. a background raster layer) — animate on transparent layers.

## 4. Tools and dockers
Onion Skin docker, Animation Timeline, Brush tool, Transform tool (to nudge a drawing into the right spot).

## 5. Workflow
1. Draw keys A and B on separate keyframes (transparent layer).
2. Create the breakdown frame between them; turn onion skin on with offsets -1 and +1 only.
3. Set Tint ~50%, previous red / next green; lower opacity on +/-2 if you enable them.
4. Draw the breakdown on the arc, not on the straight line between A and B; favour the key you want the motion to ease into (spacing).
5. For inbetweens, show the two neighbours only; flip between frames to check for popping.
6. Turn onion skin off to judge the final drawing cleanly.

## 6. Shortcuts
No default shortcut for toggling onion skin in 5.3.5 (action `toggle_onion_skin` is unbound). Studio profile: **Alt+O**.

## 7. Buffett example
Warren lifting a Coke bottle out of the carrier: keys = hand on bottle (down) and bottle at chest; breakdown = bottle
lifted and tilted toward him, drawn above the straight line so the bottle travels on an arc; onion skin red/green
shows that the bottle stays the same size and the fingers keep the same grip.

## 8. Common mistakes
- Too many offsets on at full opacity: the canvas becomes mud.
- Animating on an opaque layer (onion skin silently disabled).
- Tracing the midpoint of A and B for every inbetween (mechanical, no ease, no arc).

## 9. Exercise
Head turn, 3/4 left to 3/4 right in 12 drawings: keys, a breakdown with the head dipping (arc), inbetweens; keep ear, eye line and nose aligned using onion skin.

## 10. Quality standard
When scrubbed, no feature changes size or position except as intended; traced paths of nose tip and hand form smooth arcs.
