# Quality control

Every review writes a short `qc/<shot>.md` with PASS / FAIL per line and a note. A FAIL on any line marked **(hard)**
rejects the shot. Review on the stills sheet (first, middle, last frame + every second) and at full speed.

## A. Character art (per model sheet or new drawing)
1. **(hard)** Resembles the approved model: same head shape, ears, nose, brows, hair part (compare side by side).
2. **(hard)** Built from anatomy and gesture, not geometric shapes; silhouette reads filled black at 200 px tall.
3. Hands have fingers, knuckles and a purpose.
4. At least three values per major form, light from the shot's key direction.
5. Skin smooth and warm, no noise texture; edges vary (soft turns, crisp contrasts).
6. Clothes and hair have masses that can move (secondary action available).

## B. Animation (per acted shot)
1. **(hard)** The character performs an actual action, written in the spec, visible on screen.
2. **(hard)** Not a camera move on a still picture presented as animation.
3. Key poses tell the story with the inbetweens removed (check keys-only playback).
4. Anticipation before main actions; follow-through and overlap after.
5. Arcs on head and hand paths (trace with onion skin: no zig-zag or linear jumps).
6. Spacing eases into and out of keys; holds are alive (blink, breath, drift).
7. No popping: volumes and features consistent frame to frame.
8. Timing matches the narration beat and the action's weight.

## C. Shot (composite)
1. **(hard)** Density gate (style skill 3A): five layers present; counts meet the table for the shot size; empty share <= 25% and largest patch <= 8% for painted shots (owner-approved 2D calibration, 3 Dec 2026; sombre 30% / 10%), checked with `wbt_frame_qc.py`.
2. Composition has depth: FG, hero, MID, BG separable; the eye lands on the hero first.
3. Lighting convincing and consistent across layers (shadow direction, colour temperature).
4. Camera movement is motivated and different from the previous shot.
5. The background is interesting: period detail, life in the midground.
6. The shot communicates its narration line without the narration (mute test).
7. Matches the style bible (palette, brush finish, no banned items).
8. **(hard)** No illustrated-slide feel: if a viewer would describe it as "a picture with a slow zoom", it fails.

## D. Sequence and film
1. Character continuity between shots (costume, props, screen direction).
2. 4-7 shots per minute; no two consecutive shots with the same move or framing.
3. Transitions motivated (match cut, action cut, idea transition); dissolves rare.
4. Audio: voice clear, music ducked, ambience present, sync within 2 frames.
5. Facts: every claim matches `research_factcheck.md`; dramatizations labelled once per scene.
6. Technical: 1920x1080, 24 fps, H.264 + AAC, no black frames, loudness around -14 LUFS for YouTube.

## Scoring for the 60-second quality gate
Each of the owner's ten questions is scored 1-5 by me with a written reason, then by the owner. The gate passes when
every question averages >= 4 and no hard line fails. The owner's judgment overrides the score.
1 resembles model · 2 detail · 3 lighting · 4 depth · 5 actual action · 6 natural animation · 7 meaningful camera ·
8 interesting background · 9 communicates narration · 10 matches identity.
