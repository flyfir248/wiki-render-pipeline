---
name: wbt-animation-craft
description: Motion, acting, editing and review techniques for Weird But True 2D and 3D animation (Three.js, Blender, Krita, Painted Diorama), distilled from 100 public animation skills. Use with the weird-but-true-visual-style skill when blocking, animating, cutting, sound-syncing or QC-ing any shot.
---

# Weird But True — Animation Craft

Version 1.0 (21 Dec 2026). A companion to `weird-but-true-visual-style` (v1.3). That skill says what the channel
looks like; this one says how things move, how shots cut together and how to check the motion before a render.

**Order of authority.** The style skill wins every conflict (its numbers, profiles, density gate, Shorts rules,
render budget and mistakes list). Where this file repeats one of its numbers, the style skill's value is the one
that counts. Section 11 lists the conflicts already resolved.

**Where this came from.** On 21 Dec 2026 we read the source of the 100 skills listed at claude-skills.art/skills
(99 of 100 repositories; one was unavailable). Nothing here is copied code: every rule is restated in our own words
and adapted to our engines and limits. `references/skills-catalogue.md` lists every skill, what it does, and what we
took from it. No third-party skill is installed; read the catalogue before installing one (section 12).

**How to use it.** Read sections 1-3 before animating any shot, section 4 for 2D characters, section 5 for 3D,
section 6 when cutting, section 7 for sound timing, section 8 before every render. Add new lessons to section 10.

## 1. Determinism (every engine)

Every frame must be computable on its own, in any order, because renders are chunked and resumed (style section 13)
and Remotion, the Three.js renderer and parallel workers all draw frames out of order.

- **State is a pure function:** `state = f(t, inputs)`. No state carried between frames, no frame-by-frame physics,
  no `Math.random()` while rendering. Scatter with a seeded hash, `rnd(seed, i)`; seed per object, not per frame.
- Derive velocity by sampling the pure function (`f(t + dt) - f(t)`), never by remembering the last frame.
- A simulation that must carry state (cloth, smoke, rigid bodies) is baked first (Blender to `09_CACHE`), then
  played back by `t`.
- Line boil and jitter use a per-element seed (`boilSeed(id)` or similar) so a moving element doesn't make every
  element drawn after it re-boil.
- In Three.js, `mixer.update(delta)` overwrites bone poses: apply procedural overrides (a head turn, a look-at)
  **after** the mixer update. Better still, set `mixer.setTime(t)` from the shot clock so playback is deterministic.
- Test: render frame N directly, then render N-1 then N. The two frame-N images must be identical.

## 2. Block before you animate

Name the action in one sentence before touching keys: *subject, intention, force, destination, feeling.*
("The dog lifts its head toward the doors, hopeful.")

**Phase table.** Write the event poses as data, with a duration for each, before choosing easing curves:

| Phase | What it does | Typical share of the action |
|---|---|---|
| Rest / setup | the pose before anything happens | hold |
| Anticipation | a small move the opposite way, pointing at what comes | 15-25% |
| Launch / commitment | the fastest part; most travel in the first 4-8 frames | 10-20% |
| Passing | the in-between that sets the arc | — |
| Apex / decision | samples bunch up here; a 2-frame hold when a character realises something | 5-15% |
| Contact / impact | squash, the hit, the catch | 1-3 frames |
| Overshoot | one small pass beyond the target (never on rigid objects) | 5-10% |
| Settle | back to rest, slower than the launch | 15-25% |

For each phase note: duration, path, velocity at both boundaries, pivot, contact constraint (a planted foot, a held
prop), and the silhouette the viewer must read. A camera move uses the same idea: establish, accelerate, reveal,
brake, settle.

**Build order.** (1) contacts, bounds and paths (style 3A path clearance) → (2) the primary path and timing with the
subject as a plain box → (3) poses and deformation around force and contact → (4) follow-through and overlap →
(5) secondary action that supports and never leads → (6) accents (smear, dust, shake) only where speed or impact
earns them. The primary motion must read with no blur, particles or sound.

**Timing numbers.**
- Any visible event lasts at least 100 ms: 3 frames at 30 fps, 2 drawings at 15 fps. Shorter reads as a flicker.
- Median move about 10 frames (0.33 s) at 30 fps; a single entrance ≤ 0.8 s; a longer build is a stagger of several
  elements, not one slow element. Total stagger ≤ 0.5 s.
- Exits are about 75% the length of entrances. Entrances decelerate (ease-out), exits accelerate (ease-in),
  on-screen moves ease both ends. Linear only for mechanisms (gears, wheels, a turntable, falling rain).
- Heavier things take longer and never overshoot: rigid ×1.2 duration and 0% overshoot, paper ×1.0 and 3-5%,
  rubber ×0.8 and 15-25%, smoke ×2.0 and 0%.
- **Stillness before the climax:** a 0.3-0.75 s held beat between an action and its result (the bullet stops, then
  the vest dents). Jumping straight from cause to result loses the payoff.
- Asymmetry: never equal ascent and descent, never the same curve on every channel, never both arms in sync.
- No generic `bounce` or `elastic` easing. A settle overshoot (style 19.3's Y 1.06 → 1.00) is a designed accent,
  tied to a force.

## 3. Make it alive: layered channels

A character can hit every key pose and still look like a robot. What reads as alive is how it moves between poses
and the fact that it never fully stops. Build every acting channel (hip, spine, head, each arm and leg joint) as:

**final = key pose + idle layer + follow-through + accent**

- **Key pose:** interpolate with a curve that does not drop to zero speed at every key (a flowing spline, or a hold
  made by repeating the value while the idle layer keeps moving).
- **Idle layer** (only while on screen), small and out of phase between parts and between left and right:

  | Part | Amount | Period |
  |---|---|---|
  | Breathing (body height) | ±1-1.5% | 2-3 s |
  | Limb sway | a few degrees, two waves of different period | 1.8 s and 3 s |
  | Elbows, knees, wrists | 2-5° | 2-2.5 s |
  | Head tilt | ±2° | 4-5 s |
  | Weight drift sideways | a little | 4-5 s |

  Periods must not line up into a loop shorter than 6 s (style 9: no idle loop that repeats inside 6 s).
- **Follow-through by delay, not springs:** a child part reads its parent 60-150 ms earlier at 0.3-0.6 strength.
  Counter-motion: `head(t) = own(t) − 0.45 × lean(t − 0.11 s)`. Trailing: `forearm(t) += 0.45 × (upper(t − 0.09 s)
  − upper(t))`. Hair, tails, ears, straps, coat hems, hanging signs all work this way; the phase delay grows along
  the chain and the tip moves further than the base.
- **Accent:** a wave switched on for a window (a wave of the hand, a wag, a shiver), off again at rest.

**Checks before calling a character alive:** nothing frozen while on screen; no moment where every part stops at
once; head and hands arrive after the body; left and right never mirror; weight moves side to side at least once;
the head turns at least once and the character blinks on the turn.

**Never animate only the idle layer.** Idle motion makes a held pose breathe; it is not the shot's action. Every shot
still needs one main action or story event (section 6, sustained-motion routes). Characters in the background stay
quieter than the hero.

## 4. 2D characters (Ink Folk, Buffett/Krita, any drawn rig)

These apply inside style section 19 (Painted Diorama, 15 fps drawings) and to the Krita pipeline
(`ANIMATION_STANDARDS.md`, on twos at 24 fps).

**Rig as data.** Each character is a data package, not code: parts with explicit layer order, a parent, a pivot in
the artwork's own coordinates, and rotation limits per joint (e.g. head −20° to 20°, upper arm −70° to 95°).
Mouths, eyes and pupils, and every prop a hand touches are separate parts. Store the pose library (style 19.3) as
named sets of joint angles in the same file, so "hold the point longer" is one edited row.

**Limbs.** Two segments of about equal length sharing one round joint, driven by root angle `a` and bend `e`.
Straight limbs only swing like pendulums; the bend is where acting happens. Starting angles: wave a 60°, e +110°
(forearm beside the head, waving ±10-15° every 0.6-0.9 s); hand on hip a 30°, e −95°; cheer a 55°, e +60°; arms up
in a V a 150°, e 0°; arms out for balance a 80-120°, e 0°.

**Turning without new drawings (2.5D yaw).** Within the locked card angle (style 19.2: ≤ 35° to camera), a head turn
is a sideways slide of parts by depth, for yaw −1 to 1: nose or snout 13% of head width, eyes and mouth 10%, outline
0%, ears and back hair 9% the other way (the far one tucks behind). Pupils lead the turn; blink on it.

**Faces.**
- Expressions swap through a blink or on the first frame of the motivating word (style 19.3); they never morph.
- Blinks every 3-4 s (more often when nervous): close about 110 ms, hold 30-50 ms, reopen about 190 ms (reopening
  is slower). At 15 fps that is 2 drawings closing, 1 shut, 3 opening. Occasionally a double blink.
- Gaze: one resting target plus one or two glances at something in the scene, gliding about 0.5 s and holding
  ≥ 1 s. Eyes follow a prop as it comes and after it goes.
- Talking mouths: syllables about 180 ms each, leading the sound by 1-2 frames.

**Weight and contact.**
- Weight shift: the hips slide and carry everything above; the legs rotate from the hips so the feet stay planted;
  the unweighted leg lifts slightly.
- Landing: hover a moment at the apex, fall with gravity (`lift = top × (1 − k²)`), stretch 5-10% while falling,
  arms rise just before contact; on contact squash 15-20%, arms snap out, one small overshoot, settle.
  A hop: crouch 5-10%, stretch 5-10%, parabola, same squash.
- Keep volume: when height scales by `sy`, width scales by `1 / sy^0.6`.
- Anything in the air hangs: legs limp and close, toes pointing down 60-80°, one knee folded a little.
- The contact shadow stays on the floor and shrinks with height (`1 − height / H`), so a jump visibly leaves the
  ground. A shadow that never changes pins the body.

**Props and strikes.** A prop enters from beyond the frame edge already moving. A strike: weight onto the support
side, wind-up stops at the top, contact at the **middle** of the swing (fastest point), follow-through, opposite arm
counter-swings. A launched prop flies `x = x0 + vx·s`, `y = y0 − vy·s + g·s²/2`, spins, and squashes 60-100 ms at
contact (15% along the hit, 10% wider across). A rolling prop turns `Δx / r` and eases to a stop. The character
watches it go, then reacts.

**Drawing traps (each cost a real production time).**
- Dark limbs vanish on dark sets: light limbs with dark ink, or a dark body that catches a rim light, head brightest.
- Seated characters read only in profile (thighs forward ~80°, shins down ~−80°, hips on the edge); front-on
  sitting looks like standing in front of the chair.
- A hand cannot touch the head when the head is drawn after the arms; for a hand-to-face in close-up, draw the arm
  after the head as its own sleeve from off frame.
- The raised hand is the near one; the far arm hides behind the body.
- In an insert, the arm enters from the side of frame where that character stands in the neighbouring shots, and is
  scaled up hard so it doesn't read as a stick.
- A prop near a hand gets read as the hand; keep clear space round hands.
- Doorways, windows, screens: draw what's inside, then paint the frame back over it, so nothing spills outside the
  opening.
- Under strong zoom, outline weight scales up; scale the stroke down in close-ups (style 19.2's 3.5 px target).

**AI-assisted drawings** (if ever used for in-betweens or sprites): lock identity on the first frame, generate a
small set of anchor key poses (for a loop: frame 0 = the source, 4 keys, last frame = an exact copy of frame 0),
in-between only between anchors, and never redraw a key during in-betweening. Check limb side (left stays left),
prop hand and costume on every frame. Our own rules on originality and provenance still apply.

## 5. 3D (Three.js kit and Blender)

**Three.js.**
- Skinned or multi-part GLB clones: `SkeletonUtils.clone(model)`, never `model.clone()` (copies share one skeleton),
  and reset `position` on clones not placed by `put()` (M-04).
- Time: `THREE.Timer` replaces the deprecated `Clock` in recent releases, and `renderer.setAnimationLoop`; in the
  offline renderer drive everything from the shot clock `t`, not a timer.
- A shader patch that moves vertices (wind in trees, flags, water) must also patch the shadow pass: give the mesh a
  `customDepthMaterial` with the same `onBeforeCompile`, or leaves sway while their shadows stand still.
- Ambient occlusion: hide sky, particles and glass from the AO pass (`userData.noAO`); AO darkens whatever it sees.
- Shadows: one shadow-casting sun, frustum fitted to the view and snapped to whole texels so edges don't shimmer
  during a camera move; offset coplanar decals 1-2 cm to stop z-fighting.
- Camera flights between two vantages rise over the midpoint and ease in and out; a straight lerp clips through
  buildings (M-06).
- **Sight-line cull:** before rendering, cast rays from every camera key to the subject and hide anything that blocks
  them (M-07); and re-check every prop within 2 m of a moving lens, which becomes a huge cut-off blob.
- Post order when an ink outline is used (Painted Diorama sets): ink pass → depth of field → bloom → tone map →
  grade. Ink merged into the DOF pass gets blurred away. Character cards go on a layer the world ink skips (they
  carry their own ink, style 19.2). Every pixel-sized post parameter scales with output height (stills at half size
  and the final must match).

**Blender.**
- Studio order: **blocking** with `CONSTANT` interpolation on golden frames (for a walk: contact, down, passing, up)
  → **breakdowns** for arcs and spacing → **spline** (`BEZIER`, auto-clamped handles to stop overshoot) →
  **polish** (offsets, moving holds, feet pinned with IK) → review in a Workbench playblast or 8 sampled frames.
- Blender 4.4+/5.x actions are slotted and layered: `action.fcurves` no longer exists. Reach F-curves through the
  channelbag for the action slot (`anim_utils.action_ensure_channelbag_for_slot(act, slot)`), or simply use
  `keyframe_insert`, which creates action, slot and channelbag. Call `scene.frame_set(f)` before reading or keying an
  evaluated pose.
- Seamless loops (a turntable, a walk cycle, a flag): key the end value one frame **past** the render range (frame
  N+1), use `LINEAR` for the looping channel, keep the camera's other channels unkeyed. A `CYCLES` F-curve modifier
  previews but does not export: bake it. Check the seam for pose pops (last frame ≠ first) and speed hitches.
- Use quaternions for bones; don't animate bone scale on anything that leaves Blender.
- Mocap or library clips (Universal Animation Library): match rest poses first (T vs A), retarget by world-rotation
  change from rest, then clean (decimate keys 0.3-0.5, smooth) and pin feet with IK before baking.

## 6. Shots and cutting

**Shot sizes change every cut.** No two neighbouring shots share size and angle. A sequence draws from: establishing
wide, medium, close-up, macro insert (a hand, a coin, a dial), over-the-shoulder (a large, dark, blurred foreground
figure filling about a third of the frame; a small one reads as a mistake), high or top-down, low angle, and a
schematic or cutaway for the mechanism (style 19.1). Cuts come from changing size, not from motion.

**Depth.** A blurred, darker foreground element in about a third of the shots. Depth of field (where the style
allows it) by shot size, as blur radius at infinity at 1080 px width: close-ups 12-16 px, mediums 10-12, wides and
aerials 0; focus on the eyes of the nearest character.

**Every hold creeps.** No held camera is perfectly still: a slow push within style section 7's limits (6-15% of
distance across the shot). A frozen span of 12 frames or more reads as a stall.

**The vector law at every cut.** How shot A leaves decides how shot B arrives: the same axis, the same direction,
matching speed, and the cut lands **mid-motion on both sides**. Never cut on a settled frame and never start the next
shot from rest. On the Z axis, direction is the sign of the scale change: a push out of A is answered by a push into
B, not a pull.

- Pick one dominant screen direction for the video (the "current") and keep ordinary transitions in it. Other
  directions are spent on meaning: up for a reveal or conclusion, push in for going deeper, pull back for an arrival
  or a big reveal. A direction change needs a visible cause (an impact, a turn of the story).
- **Carriers:** the strongest cuts hand a concrete object across at matching position and speed: the falling coin,
  the thrown ball, the train, the hand. This is how the style's required shape match cut (19.4) should work.
- Use two or three transition types per video and repeat them; most cuts are hard cuts (style 19.4).
- Never cut to an empty frame: whatever the new shot builds is already partly on at its first frame.

**Causal motion.** Chain every move so each is launched by the last: push → squash → release → flight → impact →
recoil → reveal. Effects start on the causing frame, never "shortly after". Reactions scale with mass: big things
rebound slower, small things snap. With two or more characters a listener reacts within 0.5 s (style 19.3).

**Sustained motion.** Pause the shot at any second: something meaningful must be mid-flight. Every stretch between a
shot's entrance and its exit is owned by one of: a staged reveal (information held back and paid off on narration
beats), a camera move with intent (establish → travel → arrive), a mechanism doing what the narration says (a gauge
climbs, a gear turns, water rises), or characters acting a beat. Idle breathing alone is not one of these.

**Not a slideshow.** A sequence fails if scenes change by fading one still picture into the next, if a slow zoom on a
still is the only motion, or if a scene stacks more than two levels of text. Scenes change because the world or the
camera moves.

**Impacts.** One-frame flash, a 2-frame impact drawing (2D), particle burst, and a shake that flips sign every frame
and decays over about 7 frames (inside style 19.3's ≤ 0.4° for ≤ 0.3 s).

## 7. Timing to the voice and sound

Use Whisper word timings (style 9) as the master clock. Lock the picture's timing before the sound is built; any
re-time re-opens the sound and the cuts around it.

- A cut lands about 2 frames **before** its cue word; a visual reaction lands 0-3 frames before its word.
- Numbers and labels appear on their spoken word ±0.2 s (style 10, M-17).
- A sound effect that illustrates a word lands in the **pause after** the word, never on it; give short hits an end
  point at the next shot so their tail doesn't run under the next word.
- Ambient beds under a key fact drop to about 0.10-0.15 of their level. Check every spoken word: nothing within 3 dB
  of the voice while it speaks, except deliberate hits (a title boom, the turn). Style M-21's levels still apply
  (SFX 10-14 dB under the voice, -14 LUFS, peaks ≤ -1 dBTP).
- The power or phenomenon gets a fixed **word, sound and look** that repeat every time it appears, so the viewer
  learns the grammar by the third time.

**Script shapes that pair with these rules** (alternatives to style 19.5; every fact sourced, numbers worked out
before they go in the script):
- *Misconception short (30-40 s, about 2.5-3 words/s):* "What if…" hook in action on frame 1 → the common belief →
  a turn on "But" (one hard cut or dip) → examples that build → one longer shot showing the mechanism → a payoff that
  answers the hook.
- *Story short (55-70 s):* the absurd fact in one line → year, place, pride → three or four escalating beats → the
  snap → a deadpan pair ("Luckily… / Unluckily…") → one physical idea through an everyday analogy → the rule it
  created → a callback twist.
- *Power short (15-25 s, 45-65 words):* three quick demos (small and selfish, useful, slightly uncanny) with the power
  word each time → the premise card → one real fact with a number and its cost → end on a question, never a
  resolution.

## 8. Review before rendering (the motion gate)

Style section 14's gates come first (live preview, stills sheet, `wbt_frame_qc.py`, density, paths). Add these
motion checks. Iterate on stills: a still costs seconds, a full shot costs minutes of laptop heat.

1. **Storyboard sheet first.** One key still per shot, captioned. Self-check each against: one read in a second at
   phone size; sizes change between neighbours; the subject is the brightest, sharpest thing in its area and lit from
   a visible source; depth (foreground in about a third); the world is full (3A); objects sit on surfaces with contact
   shadows; the pose says the line without the voice; continuity of costume, set and props; nothing resembling
   another channel's character. Fix and re-render only the failing shots.
2. **Motion strips.** For every action, a strip of 12 consecutive frames around the fastest moment, read like a
   flipbook: anticipation present, arcs smooth, spacing tightening into keys, contacts locked, prop glued to hand.
   `ffmpeg -ss <t-0.2> -i shot.mp4 -vf "scale=320:-1,tile=12x1" -frames:v 1 strip.png`
3. **Overview and phone checks.** A contact sheet at 2 frames per second (`fps=2,scale=270:-1,tile=6x5`) and a
   phone-width sheet at 360 px (`fps=1,scale=360:-1,tile=5x3`).
4. **Automatic motion faults** (candidates for `wbt_frame_qc.py`): a one-frame pop (frame n differs from both
   neighbours while n-1 and n+1 match); a frozen span of 12+ frames; a black or white frame; a loop seam where frame 0
   ≠ the frame after the last; an end hold longer than 1.4 s.
5. **Score it like a harsh director.** Score 1-10: hook in the first 2 s, readability at 360 px, motion quality (no
   linear moves, no dead frames), variety (something new every 2-4 s), composition, factual accuracy, sound sync.
   Write the three worst problems with timestamps, fix, re-render only the affected seconds, re-score; ship at 8+.
   The judge is not the builder: when possible a fresh reviewer, with no context, watches the frames and says what
   the video is about. If they can't, the shot fails.
6. **Readability traps to look for:** a shape that means something else (a swing on one rope reads as a hanging; a
   flag that looks like another country's); a foreground prop cut by the frame edge reading as a blob; a sign lit
   side-on going unreadable (give sign faces an unlit material); a railing at chest height crossing torsos (raise the
   lens so it crosses legs); a count on a calendar, clock or pile that doesn't match the story's moment.

## 9. Secondary motion recipes (atmosphere layer, style 3A layer 5)

Starting points in screen-relative terms; halve them when unsure. Each repeated item gets its own seeded phase and a
±20% speed and size, never all in sync.

| Subject | Recipe |
|---|---|
| Tree, grass, plant | rotate around the base 1.5-4°, 3-6 s per cycle; leaves add a small sway; tips move more than the base |
| Flag, curtain, cloth, scarf | split into strips; each offsets by the same wave with a phase that travels along the length; amplitude grows away from the fixed edge |
| Fire, candle | lean 2-4° and stretch 3-6% on two waves of different period (e.g. 0.7 s and 1.1 s); inner flame on a third; no random jitter |
| Smoke, steam | 2-3 wisps out of phase, rising while fading in and out |
| Water | ripples as rings that grow and fade; surface waves with a travelling phase; floating things bob and rock about 2° |
| Rain, snow, falling leaves | per-item loop with seeded phase, speed and drift; snow sways on a slow wave; linear fall |
| Clouds, sky | horizontal drift over 20-60 s; further layers slower (parallax) |
| Lamps, windows, screens | glows breathe 2-5% over 2-4 s; screens flicker rarely, never constantly |
| Machines, gears, clocks | gears rotate linearly at speeds set by tooth ratio; a clock hand steps once a second with an ease-out |
| Vehicles | body bobs slightly, wheels rotate linearly, scenery passes in parallax; never shake the whole frame |
| Charts, diagrams | lines draw on, bars grow from the base with a 40-80 ms stagger; the final frame equals the data |

## 10. Lessons (add a row when a note repeats)

No rows yet. Use IDs A-01, A-02, … in the style skill's section 17 format: `| ID | What went wrong | Rule now |`.

## 11. Conflicts resolved with the style skill

| Third-party advice | Our rule |
|---|---|
| Ban all idle breathing and floating as "the video is waiting" | Idle layers stay on characters (style 19.3: no still drawing over 1.5 s), but never as a shot's only motion (section 6, sustained motion) |
| Camera-facing billboard characters | Cards are yawed to camera on the first frame and locked (style 19.2, M-24) |
| Every hold creeps 0.15-0.35% per frame | Pushes stay within style section 7 (6-15% of distance per shot); the creep exists, the rate is ours |
| No captions or on-screen text | Painted Diorama captions follow style 19.4; long-form text follows style 10 |
| Dusk palette and practical lights everywhere | Bright daylight is the default (style 5); dusk and practicals for night, interior and memory beats |
| A number that counts up as a line draws | No running counters across beats (M-02); a line may draw on, the value lands as a fixed card on its spoken word |
| Film grain 2-3% | Grain ≤ 2% (style 5); off when it bloats files |
| Bounce and elastic easing for playful motion | Only designed overshoot tied to a force (section 2) |

## 12. Third-party skills

None is installed. If one is ever added, read its source first (several download models, call paid APIs such as
ElevenLabs or OpenRouter, or run setup scripts), keep its code out of our repos unless its licence allows it, and run
its output through both this skill and the style skill. The catalogue marks the few worth a closer look.

## Changelog
- 1.0 (21 Dec 2026): first version, distilled from the 100 skills at claude-skills.art/skills (catalogue in
  `references/skills-catalogue.md`).
