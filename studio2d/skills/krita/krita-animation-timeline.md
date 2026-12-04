# Krita animation timeline

Sources: Krita 5.3 manual, *Animation with Krita* (user_manual/animation.html) and *Animation Timeline Docker*
(reference_manual/dockers/animation_timeline.html); action list of the installed 5.3.5.

## 1. What it does
The Animation Timeline Docker is Krita's exposure sheet: rows are animated layers, columns are frames. It creates,
moves, copies, clones and holds drawings, sets frame rate and playback range, and plays the animation with audio.

## 2. Why it matters
V1 never used it; all timing lived in code. Timing (how many frames each drawing stays on screen) is half of
animation. The timeline is where we time keys, add breakdowns, and see the rhythm of a shot.

## 3. Interface
- Workspace: **Window > Workspace > Animation** (shows Timeline, Onion Skin, Animation Curves).
- Left of the docker toolbar: transport (previous, play/pause, stop, next), frame counter, preview controls (playback speed, drop frames), create/delete frame buttons.
- Right of the toolbar: Onion Skins menu, settings menu (playback range, frame rate, auto-key mode), Audio menu (speaker icon).
- Layer list: pin button per layer (pinned layers stay visible in the timeline; new layers are pinned by default since 4.3.0); Layer menu at its top-left.
- Frame table symbols: filled block = keyframe; hollow block = blank keyframe; coloured line = hold; diagonal stripes = active keyframe (you can only paint on the active keyframe); orange = selection; light grey in the header = cached frames.
- **Frames are not time units**: they play at the document frame rate and play speed.

## 4. Tools and dockers
Animation Timeline, Onion Skin, Animation Curves, Storyboard; Layers docker; Move tool (**T**), Transform tool (**Ctrl+T**).

## 5. Workflow (a shot)
1. File > New at the shot size (rough 960x540 or final 1920x1080); add an opaque background layer at the bottom (Render Animation renders transparency as black).
2. Set the frame rate to **24** and the playback range to the shot length in the timeline settings menu.
3. Add a paint layer per moving part (head, body, arm L, arm R, hand, prop) with **Insert** (Add Paint Layer). Name them (**F2**).
4. Draw key 1 on frame 0. On the next key frame: right-click the cell > **Create Duplicate Frame** to start from the previous drawing, or **Create Blank Frame** for a fresh drawing (blank drops the content; the manual warns about this).
5. Exposure on twos: leave a 1-frame gap after each drawing (the drawing holds until the next keyframe). Use right-click > **Hold frames > Insert Hold Frame** / **Remove Hold Frame** to stretch or shrink timing; **Remove Frame and Pull** deletes and closes the gap.
6. Colour-label keys: right-click a keyframe, pick a colour at the bottom of the menu. Studio convention: **blue = key/extreme, green = breakdown, yellow = inbetween, red = needs fix.**
7. Moving drawings: left-drag = move, **Ctrl+left-drag** = copy, **Alt+left-drag** = clone (shared drawing; edits change every clone), **Shift+left-drag** = move with all frames to the right. (The animation tutorial page says Alt-drag moves later frames; the timeline reference says Shift. Trust the timeline reference and test once.)
8. Select a range with left-drag in the table, Shift+click for a range, Ctrl+click for single frames; play with Play/pause.
9. Right-click > Keyframes > **Insert Multiple Keyframes** for a batch of evenly timed blanks (count and timing are remembered).
10. Save with **File > Incremental Backup** before every big change.

## 6. Shortcuts
Verified defaults in 5.3.5: Add Paint Layer **Insert**, Rename layer **F2**, Move tool **T**, Transform tool **Ctrl+T**,
Duplicate layer **Ctrl+J**, Save incremental version **Ctrl+Alt+S**. Timeline header: left-click = go to frame, left-drag = scrub;
Space+left-drag = pan, Space+right-drag = zoom the timeline.
No default keys exist for frame navigation, play/pause or frame creation in 5.3.5. Studio profile
(`krita/wbt_animation.shortcuts`, load manually): previous/next frame **Alt+, / Alt+.**, previous/next keyframe
**Shift+, / Shift+.**, play/pause **Ctrl+Alt+P**, blank frame **Ctrl+Alt+B**, duplicate frame **Ctrl+Alt+D**,
insert/remove hold **Alt+H / Ctrl+Alt+H**, onion skin **Alt+O**.

## 7. Buffett example
Coin count (Exercise C), 5 s = 120 frames: layers `table` (static), `coins` (animated), `hand_R`, `hand_L`,
`head`, `eyes`, `brows`. Keys (blue) at 0, 24, 48, 72, 96; breakdowns (green) at 12, 36, 60; inbetweens on twos.
The pause before he looks at the total is a 16-frame hold on the hands while the eyes and brows keep animating.

## 8. Common mistakes
- Painting on a frame that isn't a keyframe (strokes go to the active keyframe that is holding, changing earlier frames).
- Using Create Blank Frame when you meant Duplicate and losing the drawing.
- Cloning when you needed an independent copy (an edit changes every clone).
- One enormous `.kra` for a whole scene; keep a shot under 10 s.
- White background painted on the animated layer: onion skin and compositing break; draw on transparent layers.

## 9. Exercise
Bouncing coin, 24 frames: keys at contact/peak, breakdowns, inbetweens on twos except the 2 frames around contact on ones; colour-label everything; play at 24 fps.

## 10. Quality standard
Every keyframe labelled; keys-only playback tells the action; no unintended holds or pops when scrubbing; frame rate 24; shot length matches the spec within 1 frame.
