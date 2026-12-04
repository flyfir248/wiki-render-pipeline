# Animation standards

Sources: Thomas and Johnston, *The Illusion of Life* (1981), whose twelve principles are summarised at
[Wikipedia](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation); drawn-animation frame rates at
[Frame rate](https://en.wikipedia.org/wiki/Frame_rate); Krita's manual, *Animation with Krita* (5.3 docs).

## 1. Frame rates and timing
| Item | Standard |
|---|---|
| Project / delivery | 24 fps, 1920x1080 |
| Character drawings | on twos (each drawing held 2 frames = 12 drawings/s) |
| Fast actions (a snatch, a flinch, a coin dropping) | on ones for those frames |
| Holds | allowed up to ~1.5 s if eyes, breathing or a secondary element keeps moving; a "moving hold" (tiny drift via transform mask) beats a dead hold |
| Camera, parallax, transform-mask tweens | every frame (ones), always smooth |
| Rough animation | 800x450 (or 960x540) per Krita's advice to sketch small; final paint at 1920x1080 |
| Shot length | 4-10 s typical; Krita keeps every frame in RAM, keep a `.kra` at 10 s (240 frames) or less |

Krita detail: the document frame rate (Animation Timeline settings) is 24; drawings on twos are made by giving
each keyframe a 2-frame exposure on the timeline.

## 2. Workflow for any acted shot
1. **Thumbnails** (6-10 tiny poses) and the shot spec's Action field.
2. **Key poses**: the storytelling drawings (start, extreme, end). Label blue on the timeline.
3. **Timing pass**: set exposures with keys only, play it at speed (Play/pause) and adjust.
4. **Breakdowns**: the in-between that defines the arc and the spacing. Label green.
5. **Inbetweens** with onion skin on (previous red, next green by default). Label yellow/orange.
6. **Clean/paint** on separate layers per body part (head, torso, arms, hands, props), so later fixes are local.
7. **Secondary pass**: hair, clothing, fingers, a blink, breathing.
8. **Review** against the QC sheet (QUALITY_CONTROL.md section B).

## 3. The principles as checks
| Principle | Check in review | Buffett example |
|---|---|---|
| Squash and stretch | Volume stays constant; soft things (cheeks, hands, sleeves) deform, rigid things (glasses, coins) do not | Cheeks lift into the smile |
| Anticipation | A small opposite move before every main action | Eyes go to the price board before the head turns |
| Staging | One idea per moment; silhouette readable; nothing competes with the hero | Coin counting framed against a plain table |
| Pose to pose / straight ahead | Body acting pose-to-pose; hair, smoke, paper flutter straight-ahead | |
| Follow-through, overlapping action | Parts stop at different times; hand settles after the arm | Hand settles after placing the newspaper |
| Slow in / slow out | Spacing tightens near keys; no linear motion except mechanical | Camera and arm ease |
| Arcs | Heads, hands and limbs travel on curves; check with onion skin tracing | Hand path coin to box |
| Secondary action | Something supports the main action without stealing it | Fingers tap while he reads |
| Timing | Number of frames per action matches weight and mood | A pause before selling the stock |
| Exaggeration | Push key emotions ~20% past natural at the story beats | Brows jump at 202 on the board |
| Solid drawing | Volume and perspective consistent across turns | Head turn keeps ear and nose aligned |
| Appeal | The character is pleasing and readable; asymmetry in poses, no twinning | Lopsided smile from the bible |

## 4. What counts as animation
- A shot is "animated" only if a character or object **performs an action** through new drawings, a mesh/cage deformation or a transform-mask move with proper spacing.
- A camera move over still layers is a **camera shot**, not animation. Allowed for establishing shots and documents, at most 1 in 4 shots in a sequence, and still needs atmosphere and background life.
- Blink-only shots are holds.

## 5. Method choice per element
| Element | Method |
|---|---|
| Face acting, hands, body turns, walks | frame-by-frame drawings on twos |
| Whole-character slides (a walker crossing far away), vehicles, clouds, signs | transform mask on a group + Animation Curves (Bezier ease) |
| Small deformations (breathing, cloth sway, a paper bending) | transform mask in Warp or Cage mode on separate parts, or redrawn frames |
| Opacity fades, light changes | layer opacity keyframes (Krita 5+) |
| Dust, leaves, rain, crowds far away | compositor (`compose2d.py`) particle layers |

## 6. Lip sync and narration
The film is narrated, so mouths move only for on-screen speech. Use the mouth set (A, E, O, M/B/P, F/V, rest), on
twos, lead the sound by 1-2 frames. Krita plays audio with the timeline but shows no waveform: mark syllable frames
in the shot spec from the WAV first (e.g. with ffmpeg silence detection), then key to them.
