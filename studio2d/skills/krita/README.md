# Krita skill library (Weird But True 2D)

Krita version on the laptop: **5.3.5** (`D:\BlenderWorkspace\Krita\Krita (x64)`). Manual used: docs.krita.org 5.3.

## Verification rules used in these documents
- Menu paths, dockers, tool options and behaviour come from the Krita 5.3 manual (pages listed in each doc).
- Keyboard shortcuts were checked against the **installed** 5.3.5 action files (`share/krita/actions/*.action`) and
  the default profile (`share/krita/shortcuts/krita_default.shortcuts`). Only shortcuts confirmed there or stated by
  the manual are given as defaults.
- **Animation actions ship with no default shortcut in 5.3.5** (previous/next frame, previous/next keyframe,
  play/pause, create blank/duplicate frame, hold frames, onion skin toggle: all empty in the action file and `none` in
  the profile). The studio profile `../../krita/wbt_animation.shortcuts` binds them to keys that do not clash with any
  default (checked by script). Load it yourself via **Settings > Configure Krita... > Shortcuts**, then the profile
  load button; it changes your Krita settings, so it is not loaded automatically.
- Brush preset names are the ones listed by the installed Krita (`01_PROJECTS/buffett2d/krita_tests/presets.txt`).
- Where the manual and the app might disagree (noted inline), test in the app before relying on it.

## Index
| Doc | Use it for |
|---|---|
| krita-illustration.md | Painting a finished illustration from thumbnail to polish |
| krita-painterly-brushes.md | Choosing and tuning brushes for the gouache look |
| krita-character-design.md | Designing a character from gesture and anatomy |
| krita-character-consistency.md | Model sheets, reference sets and keeping a character on model |
| krita-background-painting.md | Period environments with the five-layer plan |
| krita-animation-timeline.md | Frames, keyframes, holds, clones, labels, playback |
| krita-onion-skin.md | Drawing inbetweens and checking arcs |
| krita-animation-curves.md | Tweening opacity and transform masks with easing |
| krita-transform-masks.md | Non-destructive moves, warps and cage deformations |
| krita-storyboarding.md | Storyboard Docker, boards to animatic |
| krita-character-acting.md | Planning and animating a performance |
| krita-walk-cycles.md | Walks and walking through a scene |
| krita-facial-animation.md | Eyes, brows, mouths and lip sync |
| krita-parallax-and-depth.md | Multi-plane layers and camera moves |
| krita-rendering.md | Render Animation, image sequences, FFmpeg, compositing hand-off |
| krita-quality-control.md | Reviewing art and animation inside Krita |

Every doc has the same ten sections: what it does, why it matters, interface, tools/dockers, workflow, shortcuts,
Buffett example, common mistakes, exercise, quality standard.
