# Current pipeline audit: Warren Buffett 2D documentary V1

Audited 5 Dec 2026 on the laptop (D:\BlenderWorkspace) against the delivered file
`01_PROJECTS/buffett2d/release/buffett_upload.mp4` (1920x1080, 24 fps, H.264 + AAC, 601.0 s)
and the code on branch `claude/project-thread-hyyltn` (`buffett2d/`) plus `04_PIPELINES/krita2d/`.
Nothing was deleted, moved or overwritten during the audit.

Evidence used: every one of the 61 shot manifests (`buffett2d/shots/*/shot.json`, `T1-T3.json`) was
parsed by script, the painter, compositor and edit scripts were read, and a 40-frame contact sheet (one frame
every 15 s) was pulled from the release file (`09_CACHE/buffett_v2_audit/sheet.jpg`).

## 1. How V1 was actually made, in one paragraph

No drawing was done by hand and no drawing happened in Krita. Every character, prop and building was
**written as Python coordinate lists** (polygons, ellipses, tapered polylines, hatch regions) in
`tools/warren2.py`, `tools/kit2.py`, `tools/props.py`, `tools/s1.py` ... `tools/s9.py`, `tools/t*_art.py`.
Those were exported as "ops" JSON. On the laptop, Krita 5.3.5 was launched headless-ish by an autostart
plugin (`krita2d_autopaint`) and `krita2d.py` **re-filled each polygon with textured brush strokes**
(Bristles, Dry Brushing, Pencil-2 presets) and exported a flat transparent PNG per layer. A numpy/OpenCV
compositor (`tools/compose2d.py`) then slid those PNGs past a virtual camera, and `tools/edit.py` cut the
shots together with dissolves, added captions, a synthesised music bed, Kokoro TTS narration and grain.

So Krita was used as a **brush-texture rasteriser**, not as an illustration or animation tool. That single fact
explains almost every point in the critique.

## 2. Stage by stage

| Stage | Tool | Automated or manual | What it really does |
|---|---|---|---|
| Research, script | `docs/research_factcheck.md`, `docs/script.md` | Claude, written | Solid. Facts were checked against AP, Berkshire letters, CNBC. Keep. |
| Storyboard | `docs/storyboard.md` | Claude, written table | 52 shots, one row each. No thumbnails, no animatic, no timing per action. |
| Character design | `tools/warren2.py` (`bust()`) | Code | Warren is a **bust** (head + shoulders) built from ~40 hand-typed polygons in a 1000-unit "design space", 3/4 view facing right only. Ages are colour and hair swaps of the same polygons. No turnaround, no arms/hands attached, no expression rig beyond brows/mouth presets. |
| Props, buildings, extras | `kit2.py`, `props.py`, scene scripts | Code | Rectangles, ellipses and simple polys; extras are capsule bodies with round heads. |
| Painting | Krita 5.3.5 via `krita2d.py` + autostart plugin | Automated, one Krita launch per 6 layers with a heat gate | Fills each polygon with 20-80 jittered textured strokes plus shadow/light bands. Output: flat PNG per layer. **No .kra files exist anywhere in the workspace.** |
| Layering | `shots/*/shot.json` | Code | 300 layers across 61 shots, tagged FG/HERO/MID/BG for the density gate. Backgrounds and characters **are** separate layers. |
| Animation | `compose2d.py` | Code | See section 3. |
| Camera | `compose2d.py` | Code | 2D parallax: each layer moves by `depth x camera offset`, plus zoom. 56 of 61 shots move the camera. |
| Transitions | `edit.py assemble` | Code | `dissolve`, `morph` (a dissolve), `whip` (motion-blurred push), `wipe`, `fade`, hard cut. |
| Lettering | `edit.py world_text` | Code | Certificate, board prices, sign, newspaper set in Caladea/Liberation serif and glued to a layer. |
| Sound | `edit.py audio`, `tts_b2d.py` | Code | Kokoro TTS voice (am_michael), procedurally synthesised music per scene, three synthetic SFX (whoosh, tick, chime) and noise "murmur". No foley, no ambience recordings. |
| QC | density counts printed by the compositor, contact sheets | Code + a look | Counts objects per layer; nothing checks acting, pose variety or appeal. |

## 3. What is really animated (measured over all 61 manifests)

| Kind of movement | Count | Comment |
|---|---|---|
| Camera move (pan, push, crane) | 56 of 61 shots | The main source of motion. This is the "slide with a moving camera" feel. |
| Layer translated along a path | 29 of 300 layers | A whole PNG slides (walkers, a car, a train). The body does not deform. |
| Sine "bob" | 20 layers | A walker bounces up and down; legs do not move. |
| Sine "sway" | 27 layers | Trees, signs, hanging things rotate a few degrees. |
| Drawing swaps (`frames`) | 24 layers | 13 heroes have **2 drawings** (eyes open / closed), 8 have 4, 1 has 3, 1 has 5. Used for blinks, a smile, a mouth open. |
| Procedural atmosphere | 141 instances | Dust, leaves, birds, light shafts, haze, ticker tape. |
| Frame-by-frame character acting | **0** | No arm, hand, head-turn, walk cycle or body action anywhere. |

Hands that appear to act (turning a page in 1.3, pen in 8.6, the phone in 7.5) are separate hand PNGs
translated along a path; the fingers never change shape.

## 4. How character consistency was maintained
By construction: every Warren is the same `bust()` function with an age dictionary (colours, hair outline,
glasses type, head scale). That kept him consistent, but it is also why he looks the same in every shot: one
angle, one silhouette, one posture. Howard, Graham, Munger and Abel are the same function with a different
head scale and colours, so the supporting cast all share Warren's face.

## 5. Which elements are static, which move (by chapter, from the contact sheet)
- **Opening portrait (0:10):** static bust at a desk, camera push-in, blink swap. Face is the generic `bust()`.
- **Childhood (0:55-1:30):** the same 3/4 bust of the boy appears in at least four consecutive shots (1.5, 1.6, 2.1, 2.3). In 2.3 the whole bust PNG slides left-to-right with a bob to fake walking.
- **First stock (2:10-3:00):** board prices change by lettering swaps (this is real, readable storytelling), but the boy and clerks are static cut-outs; clerks are capsule shapes.
- **Graham (3:36-3:58):** blackboard with ruled lines, Graham static in front of it; the "notes" shot is a static page with a pen PNG sliding.
- **Berkshire (5:10-6:20):** mill, sign, insurance "float" metaphor are static layers + camera move; the "factory becomes landscape" shot is a dissolve between plates.
- **Apple / portfolio (7:00):** generic capsule customers and a hand+phone; read as diagram symbols.
- **Ending (9:42-9:55):** walker drawings swap age as the layer slides across the T1 street, which is the right idea, but the camera composition of the child and elder versions does not match.

## 6. Root causes, in order of impact
1. **Drawings come from typed coordinates.** Anything built from 10-40 control points per shape will look geometric no matter how good the brush texture is. Paper grain and bristle strokes on top of a polygon are still a polygon. This is the single biggest gap to the references.
2. **No character is drawn more than once.** One 3/4 bust per character means no poses, no acting, no hands, no new angles. Repetition in the childhood sequence is a direct consequence.
3. **Animation lives in the compositor, not in drawings.** Translation, bob, sway and blink swaps are cut-out tricks. The principles in the critique (anticipation, arcs, follow-through, overlap) require new drawings or deformations per pose, which the pipeline cannot express.
4. **Storyboard is a table, not boards.** Shots were never drawn as thumbnails or timed as an animatic, so "what happens during the shot" was never designed; only "what is in the shot".
5. **Krita's animation features were never touched:** no timeline, keyframes, onion skin, transform masks, animation curves, storyboard docker, reference docker, clones or file layers.
6. **Supporting cast reuse Warren's face** and extras are capsule people, which flattens every scene with crowds.
7. **Audio is synthetic.** Music beds and three SFX are generated by code; there are no recorded ambiences or foley. (The critique did not review audio; this needs its own pass.)

## 7. What to keep
- Research, fact-check and narration script (accurate, sourced).
- Chapter palettes and the five-age concept in `style_guide.md` / `character_bible.md` (the written design is good; the drawings did not live up to it).
- Layer discipline (FG / HERO / MID / BG / ATMO per shot) and the density gate.
- The compositor as a **final compositing and camera** stage for parallax and atmosphere; it is good at that.
- `edit.py` lettering approach (no AI lettering, period type set by hand).
- The heat-gated, one-Krita-at-a-time job runner, for any batch work that remains scripted.

## 8. What has to change (detailed in PRODUCTION_PIPELINE.md)
- Characters and key backgrounds must be **drawn as images** (not typed as coordinates): either painted in Krita by a person, generated with an image model under a locked model sheet and then repainted/cleaned in Krita, or a mix. This is an owner decision; see "Open decision" below.
- Each shot becomes its own `.kra` file using Krita's animation timeline, with key poses, breakdowns and inbetweens at 12 drawings per second where a body acts, and transform masks for moves that do not need new drawings.
- Boards and a timed animatic precede any final art.
- Supporting characters get their own model sheets.

## 9. Open decision for the owner
What I can and cannot do honestly: I drive Krita through its Python API, which places brush strokes along
paths I compute. I cannot look at a canvas and draw with a hand the way an illustrator does, and the V1 result
is close to the ceiling of "drawings computed from coordinates". Reaching the reference style needs a different
source for the drawings themselves. The three realistic options:

| Option | Drawings come from | My job | Quality ceiling | Your effort |
|---|---|---|---|---|
| A. Image-model keys + Krita production | You generate key poses and BG plates with an image model (the method `style_guide.md` originally planned), always with the locked model sheet attached | Write exact prompts per pose, split layers, repaint and fix in Krita, inbetween with transform masks/mesh warps, time on the timeline, composite, sound, QC | Closest to the references quickly; consistency needs strict sheets | ~1-2 h of generating per minute of film |
| B. Improved procedural drawing | My code, with far more construction (anatomy-based figures, many more control points, multiple angles, hands) | Everything | Better than V1, still visibly constructed | None |
| C. Human illustrator for keys | You or a freelance artist paint model sheets and key poses in Krita | Everything after the keys | Highest | Cost or your drawing time |

Recommendation: **A**, starting with the model sheet and the coin-counting exercise, because it attacks the
biggest gap (drawing quality) directly. The documents and Krita project templates in this folder work for all three.

## 10. Missing inputs
- The two user reference illustrations used as the art-direction foundation are **not on the laptop or in the
  project library** (only described in words in `style_guide.md`). They need to be saved into
  `D:\BlenderWorkspace\05_REFERENCES\buffett2d\` before style frames are judged against them.
