# Catalogue: the 100 skills at claude-skills.art/skills

Read on 21 Dec 2026 from each skill's source at the commit the site pins. The site is a third-party directory, not
run by Anthropic, and every skill has its own author and licence. Nothing below is installed or copied; "Took" names
the section of `../SKILL.md` where an idea was restated in our own words.

**Verdicts.** **Adopted:** techniques now in our skill. **Reference:** not adopted, but worth opening for a specific
future job (named). **Not relevant:** web UI, mobile, product promos, games, or a look that conflicts with ours.

| # | Skill (author) | What it does | Verdict | Took / why not |
|---|---|---|---|---|
| 1 | 3D Cartoon "What If" Explainer (artemnovitckii) | Three.js 9:16 cartoon explainer: question, twist, slow-mo impacts, whip cuts | Adopted | Misconception script shape (7), stillness before impact (2), shot every 2-4 s on caption beats, ride behind a projectile in 9:16 |
| 2 | Stick Figure Explainer (artemnovitckii) | Canvas stick-figure reel timed word by word, synthesized SFX | Adopted | Hook in action on frame 1, word-timed shots, warping shots onto a new voice take with the same words (7) |
| 3 | Minimal Line Art (artemnovitckii) | Black-and-white line steps, hopping dot, one line of text | Not relevant | Look conflicts with ours |
| 4 | 3D Map Route (artemnovitckii) | Self-drawing route on a 3D city, pin drop, ETA card | Reference | Map shots: one route, one pin, calm; route draw-on with camera follow |
| 5 | 3D Exploded View (artemnovitckii) | Device separating into labelled layers with leader lines | Reference | Cutaway and "what's inside" shots (style 19.1); six labels at most |
| 6 | Self-Drawing Graph (artemnovitckii) | Line draws while a number counts up | Adopted (partly) | Line draw-on (9); the running count conflicts with M-02 (11) |
| 7 | Slack GIF Creator (anthropics) | GIFs sized for Slack, easing helpers | Not relevant | Output format |
| 8 | Algorithmic Art (anthropics) | p5.js generative art with seeded randomness | Not relevant | Seeded randomness already in section 1 |
| 9 | Impeccable (pbakaus) | Frontend design and critique | Not relevant | Web UI |
| 10 | HyperFrames (heygen-com) | HTML rendered to MP4 | Reference | Only if we ever build overlays in HTML |
| 11 | Motion Doctrine (heygen-com) | Seam law, current, carriers, causal motion, no idle wobble | Adopted | Vector law, current, carriers, causal motion, sustained-motion routes, stillness before climax, timing intents (2, 6) |
| 12 | HyperFrames Registry (heygen-com) | About 450 ready-made HTML blocks | Not relevant | Generic motion-graphics blocks |
| 13 | SVG Character Animation (OpenMontageInc) | SVG rigs with GSAP/Remotion | Adopted | Pivots stay connected; pose holds long enough to read; frame-driven timelines (4) |
| 14 | Character Rigging (OpenMontageInc) | 2D rigs as data: parts, pivots, constraints | Adopted | Rig as data package with pivots and rotation limits (4) |
| 15 | Canvas Procedural Animation (OpenMontageInc) | p5.js particles, weather, walk cycles | Adopted | Procedural weather and environment motion (9) |
| 16 | Animate (emilkowalski) | Build order for an animation: should it animate, purpose, curve, exit | Adopted (partly) | Entrance/exit easing direction (2); the rest is UI |
| 17 | Review Animations (emilkowalski) | Strict review of UI motion | Not relevant | UI interactions |
| 18 | Improve Animations (emilkowalski) | Audit a codebase's motion, write plans | Reference | Pattern for a future audit of `wbt_kit.js` motion |
| 19 | Huashu Design (alchaincyf) | HTML prototypes, slides, animations (Chinese) | Not relevant | Design studio workflow |
| 20 | Anatomy (wheresryan22) | Isometric SVG explainer objects | Reference | Diagram inserts that explain a mechanism as a physical object |
| 21 | GSAP Core (greensock) | GSAP tweens, easing, stagger | Not relevant | Web library |
| 22 | GSAP Timeline (greensock) | GSAP sequencing | Not relevant | Web library |
| 23 | GSAP ScrollTrigger (greensock) | Scroll animation | Not relevant | Web |
| 24 | Video Shotcraft (Vincentwei1021) | Remotion product promos from web pages | Not relevant | Product promo |
| 25 | Fixing Motion Performance (ibelick) | Janky CSS/JS animation fixes | Not relevant | Browser UI |
| 26 | Remotion Best Practices (remotion-dev) | Router for Remotion rules | Reference | Only if we adopt Remotion |
| 27 | Remotion Markup (remotion-dev) | Remotion content and effects | Reference | Same |
| 28 | Remotion Create (remotion-dev) | New Remotion project | Reference | Same |
| 29 | PixelFX (patch-gg) | 244 pixel-art effects | Not relevant | Pixel art |
| 30 | Transitions.dev (Jakubantalik) | CSS UI transitions | Not relevant | UI |
| 31 | Transitions Polish (Jakubantalik) | UI motion tokens | Not relevant | UI |
| 32 | AI UI Generation Effect (Jakubantalik) | "AI is generating" reveal | Not relevant | UI |
| 33 | SRT Whiteboard Animation (geeklee) | SRT to hand-drawn whiteboard MP4 (Chinese) | Not relevant | Whiteboard look |
| 34 | Three.js Animation (CloudAI-X) | Keyframes, skeletons, morphs, clip blending | Adopted | Mixer/override order, SkeletonUtils.clone, Timer (1, 5) |
| 35 | Three.js Shaders (CloudAI-X) | GLSL and TSL shaders | Reference | Vertex displacement, dissolve, fresnel patterns for effects |
| 36 | Sprite Gen (aldegad) | Game sprites from GPT/Grok | Not relevant | Image-model sprites |
| 37 | Anything to Explainer (Vincentwei1021) | Topic to narrated Remotion explainer (Chinese) | Not relevant | Black motion-graphics look |
| 38 | Motion Design (LottieFiles) | Timing, easing, choreography, principles | Adopted | Material-based durations and overshoot, stagger budgets, enter longer than exit (2) |
| 39 | Oil Motion (oil-oil) | Video frames to interactive web animation | Not relevant | Web |
| 40 | Pixel to Motion (nolangz) | Logo to SVG to animated intro | Reference | A channel logo sting, if one is wanted |
| 41 | Huashu Motion (alchaincyf) | Motion graphics as editable code | Not relevant | Product films |
| 42 | Cartoon 3D Short (mromidev) | Flat cartoon characters in an inked, painted 3D town, Three.js in Remotion | Adopted | Closest to Painted Diorama: post order, ink on world not cards, DOF by shot size, every hold creeps, impact flip-shake, sight-line culling, story-short script shape, readability traps (5, 6, 7, 8) |
| 43 | Story to Hand-drawn Video (gnipbao) | Chinese stories to hand-drawn Remotion videos | Not relevant | Look and language |
| 44 | Video Talkcraft (Vincentwei1021) | Talking-head scripts to Remotion (Chinese) | Adopted (partly) | Measuring stillness on sampled frames instead of waiting for a full render (8) |
| 45 | Bang Motion (bangtutorial) | Browser motion graphics, anti-slideshow tests (Indonesian) | Adopted | "Not a slideshow" tests (6) |
| 46 | Disney Animation Rules (vibe-motion) | 12 principles as engineering rules | Adopted | Action sentence, phase table, build hierarchy, determinism, tune by spacing (1, 2) |
| 47 | Brand Launch Video (vibe-motion) | 15-30 s brand videos | Not relevant | Marketing |
| 48 | Remotion 3D Ticker (vibe-motion) | Endless 3D image ticker | Not relevant | Effect |
| 49 | Design Motion Principles (kylezantos) | UI motion audit | Not relevant | UI |
| 50 | Motionmaxxing (Tejashmakwana) | Senior motion-film direction, measured craft laws and gates | Adopted | Land decelerates / leave accelerates, median move about 10 f, nothing grows from zero, end hold ≤ 1.4 s, no dead frame (2, 8) |
| 51 | Reanimate (NiazMorshed2007) | Clone an animation frame by frame from a reference | Reference | The verify-against-reference loop, for matching our own reference test |
| 52 | Papermorph (DozenTwelve) | Web books, paper-puppet films, scroll stories | Not relevant | Paper-puppet look |
| 53 | Business Motion Film (echris6) | Business ads with AI footage | Not relevant | Ads |
| 54 | Motion for React (freshtechbro) | Framer Motion | Not relevant | Web |
| 55 | Anime.js (freshtechbro) | Anime.js | Not relevant | Web |
| 56 | Rive Interactive (freshtechbro) | Rive state machines | Not relevant | Interactive UI |
| 57 | Manim Community (adithya-s-k) | Math animation in Python | Reference | A maths or physics diagram insert |
| 58 | Manim Composer (adithya-s-k) | Idea to scene-by-scene Manim plan | Reference | Same |
| 59 | ManimGL Best Practices (adithya-s-k) | ManimGL scenes | Reference | Same |
| 60 | 3D Viz Pro Max (viettranx) | 3D scenes and explainers with grounded subject knowledge | Adopted (partly) | Solve the hardest object first; fact-check claim → model → rendered result; never describe an unseen frame (8) |
| 61 | Video Spec Builder (feicaiclub) | Questions that produce a second-by-second video spec (Chinese) | Reference | Our shot plans already cover this |
| 62 | Auteur (agiwhitelist) | Cinematic websites | Not relevant | Web |
| 63 | Guizang Product Video (op7418) | Software promos (Chinese) | Not relevant | Product promo |
| 64 | Remotion Motion Graphics (haidrrrry) | Intros, outros, captions in Remotion | Not relevant | Remotion motion graphics |
| 65 | Code Animation Prompts (XiaoyeCodes) | 341 code-animation styles (Chinese) | Not relevant | Style menu conflicts with a fixed channel look |
| 66 | Motion Web (feitangyuan) | Motion-first websites | Not relevant | Web |
| 67 | Blender Animation (EL4CTEO) | Blender 5.2 actions, F-curves, NLA, retargeting, loop checks | Adopted | Blocking → breakdowns → spline → polish, slotted-action API, loop pop and hitch checks, retargeting (5) |
| 68 | Blender Character Rigging (EL4CTEO) | Rigify, IK/FK, skinning, validation | Reference | If we rig the Universal Base Characters ourselves |
| 69 | Motion Design (howseen-ai) | Code-only motion design pipeline, critique loop | Adopted | Contact sheet, strip and phone sheets, 1-10 scoring until 8+, judge ≠ builder, pop detector, deterministic Chromium flags (8) |
| 70 | Motion Principles (AThevon) | UI timing, easing, accessibility | Not relevant | UI |
| 71 | SwiftUI Motion (AThevon) | SwiftUI animation | Not relevant | iOS |
| 72 | Compose Motion (AThevon) | Jetpack Compose animation | Not relevant | Android |
| 73 | Rossark Motion (rossark0) | Bringing illustrations to life: faces, acting, nature, machines | Adopted | Layered channels, follow-through by delay, blinks, limbs, 2.5D yaw, weight, landing, hanging feet, shadows, strikes, secondary recipes (3, 4, 9) |
| 74 | 3D Icon (samyost1) | Animated transparent 3D icons via image and video models | Not relevant | Paid generators, icon format |
| 75 | Spine Animation (GenielabsOpenSource) | 2D skeletal Spine animation from art | Reference | Bone hierarchy and part splitting, if Ink Folk ever moves to a skeletal rig |
| 76 | Motion Effects (charlie947) | 16 looping UI motion effects | Not relevant | UI |
| 77 | Launch Video (charlie947) | 30-45 s product launch video | Not relevant | Product promo |
| 78 | Animated Chart (charlie947) | Looping animated charts | Adopted (partly) | Every value stays exactly as given; bars grow from the base (9) |
| 79 | Whiteboard Video (trustfuture) | Excalidraw-style draw-and-explain (Chinese) | Not relevant | Whiteboard look |
| 80 | HyperFrames Motion Director (geekjourneyx) | Cinematic HyperFrames promos (Chinese-first) | Not relevant | Promo |
| 81 | Kinetic Reel (tuzhechen2005) | Kinetic typography reels | Not relevant | Typography look |
| 82 | Painted Animation (tuzhechen2005) | Watercolour-and-ink cartoons with p5.brush | Adopted | Pure functions of t, boil seed per element, reads list per shot, transitions at every seam, doorway layering, outline scaling under zoom (1, 4, 8) |
| 83 | Remotion Video (wshuyi) | Remotion with TTS narration (Chinese) | Not relevant | Remotion tutorial videos |
| 84 | UE Animation System (quodsoler) | Unreal C++ animation | Not relevant | Unreal |
| 85 | UE Sequencer Cinematics (quodsoler) | Unreal cutscenes | Not relevant | Unreal |
| 86 | Blueprint Animation (moguzbulbul) | UX decision explainers | Not relevant | UX case studies |
| 87 | Shader Art Coding (gokayfem) | Shadertoy-style GLSL | Reference | Procedural sky, water or cloud shaders |
| 88 | Kubai Icons (kubai087) | Icon sets with hover morphs (Chinese) | Not relevant | Icons |
| 89 | Xilo Opus Video (Kianzzz) | Code videos across many engines (Chinese) | Not relevant | Generic |
| 90 | Archscribe (lazypay) | Hand-drawn architecture diagrams | Not relevant | Tech diagrams |
| 91 | Game Character Sprites (tachikomared) | Pixel-art sprite sheets | Not relevant | Pixel art |
| 92 | MathLens (shuyicc) | Maths problems to narrated Manim (Chinese) | Adopted (partly) | Animation cues anchored to narration keywords (7) |
| 93 | Motion to Code (lovisdotio) | Rebuild a motion video as SVG + GSAP | Not relevant | Web |
| 94 | MuAPI Director (Anil-matcha) | Paper-collage explainers | Not read | The repository could not be downloaded on 21 Dec 2026 |
| 95 | Scroll Film (Moh4696) | Scroll-scrubbed 3D film | Not relevant | Web |
| 96 | Cursor Rig (Moh4696) | Painted character following the cursor | Not relevant | Web, image models |
| 97 | Three.js Scene (Moh4696) | Procedural 3D scenes with proper light and post | Adopted | Shadow-pass patch for moving vertices, AO exclusions, texel-snapped shadows, flights over the midpoint, decal offsets, real dimensions first (5) |
| 98 | What If Animation (kelano86) | Stick-figure What If episodes in Remotion/SVG with ElevenLabs | Adopted | Shot-size grammar, pace, storyboard self-check, motion grids, drawing traps, sound in the pause after the word, mixcheck, power word/sound/look, power-short script (4, 6, 7, 8) |
| 99 | Perfect Loop (kevinbadi) | Seamless 360° Blender turntable | Adopted | Key at N+1, linear loop channel (5) |
| 100 | 2D Image to Motion (WU-HAOTIAN34) | Character image to animation frames and sprite sheet | Adopted (partly) | Anchor keyframes and identity lock for AI-assisted in-betweens (4) |

**Totals.** Adopted or partly adopted: 26. Reference for a later job: 18. Not relevant: 55. Not read: 1.
