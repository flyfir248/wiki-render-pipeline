# Style bible: Weird But True painterly 2D documentaries

Identity: **painterly 2D documentary animation, with selective frame-by-frame character acting and cinematic
compositing.** Applies to every 2D film; the Buffett film is the first. The channel style skill
(`.claude/skills/weird-but-true-visual-style/SKILL.md`) still applies where it is engine-neutral: section 3A
environment density (five-layer dressing plan, counts, empty-space gate), the colour-blind rule, overlays,
deaths implied not shown, packaging. Where the skill describes low-poly 3D geometry, this bible replaces it for 2D.

Art-direction foundation: the owner's two reference illustrations (to be saved in
`05_REFERENCES/buffett2d/ref1.*`, `ref2.*`). Every style frame is judged side by side with them.

## 1. The look in one paragraph
A hand-painted editorial illustration that moves. Big, confident colour shapes with two or three values each,
painted (not filled) edges that are soft where form turns and crisp where it meets a contrasting shape,
visible brush direction that follows the form, coloured-pencil or dry-brush texture in shadows and fabric,
warm sunlight against blue-grey or teal shadows, faces slightly caricatured but anatomically believable,
backgrounds rich in period detail but lighter and lower in contrast than the characters (aerial perspective).

## 2. Characters
**Construction.** Draw from gesture and anatomy, not from shapes: line of action first, then masses (head,
ribcage, pelvis), then limbs with real joints, then features. Simple shapes are a construction aid underneath,
never the final silhouette.
- **Silhouette test:** filled black, the pose must read (who, doing what) at thumbnail size.
- **Proportion:** slightly exaggerated (big heads for children, big hands and brows for the elderly), consistent per model sheet.
- **Faces carry the acting:** brows, upper lids, mouth corners and head tilt. Minimum expression set per main character: neutral, smile, concentrated, surprised, worried, talking (A, E, O, M/B/P, F/V, rest), thinking.
- **Hands:** drawn, not mittens. Four fingers and thumb, knuckles, a pose that does something (holding, counting, pointing, resting).
- **Hair and clothes:** painted as a few big masses plus a handful of loose strands; folds show where tension and gravity are (elbow, knee, shoulder seam). These are where secondary motion lives.
- **Supporting cast** gets its own design and model sheet; nobody shares Warren's face. Extras have real silhouettes (age, period clothes, posture), never capsules.

## 3. Colour
- Chapter palettes in `buffett2d/docs/style_guide.md` stay (golden afternoon / lamp amber / clear daylight / low sun).
- Each shape: one base, one shadow (cooler, darker, often more saturated), one light (warmer). Accent colour only on the story object (Coke red, the certificate green, the tie).
- Skin: warm base, red-orange in ears, nose and cheeks, cool shadow; never textured noise on skin (V1 lesson: texture on skin reads as stubble).
- Values: decide light and dark masses first in greyscale thumbnails; the hero has the strongest contrast in frame.

## 4. Lighting
One motivated key (sun, window, lamp), a fill from the environment colour, rim light only where it separates the
silhouette from the background. Cast shadows are painted shapes with a soft edge, and they fall the same way
across every layer of the shot. Light shafts and dust only where the source justifies them.

## 5. Brushes (Krita 5.3.5, see skills/krita/krita-painterly-brushes.md)
- Block-in: a large opaque Pixel brush; shapes are painted, not lasso-filled, so edges vary.
- Rendering: Color Smudge brushes (Smearing for opaque gouache/oil blending, Dulling for softer mixing).
- Texture: Bristle engine for dry-brush streaks on fabric, wood, hair; pencil-type Pixel brush for hatching.
- Paper: a brush texture in Lightness Map mode at low strength, or a single paper layer in the composite. Paper grain is a finish, never a substitute for painting.
- Line: thin warm-dark accents only on the key contours (profile, jaw, glasses, hands), varying in width.

## 6. Backgrounds
Rich, specific, period-accurate. Five-layer dressing plan before painting (3A). Perspective drawn with Krita's
assistants. Detail density falls off with distance; the frame centre of interest gets the hardest edges.
Backgrounds are painted wider than 16:9 when the camera moves (at least 1.25 x the travel). No readable painted
text: signage blank, lettered in the edit.

## 7. Composition
Rule of thirds or strong central symmetry, decided per shot. Clear foreground, hero, midground and background
planes. Leading lines toward the subject. Never centre the horizon by accident. A close-up still shows a place
behind the face. 16:9 at 1920x1080 for long-form.

## 8. Camera language
Camera moves are motivated (follow action, reveal, emotional push). Vary: lateral track, push-in, crane, locked
frame, over-the-shoulder, rack focus by layer blur. Never the same move twice in a row. A camera move does not
count as animation; every shot also needs something in the world acting.

## 9. Animation standards (summary; full rules in ANIMATION_STANDARDS.md)
Acting on twos (12 drawings per second), fast actions on ones, holds allowed when the face or a secondary element
keeps living. Every acted shot is planned as key poses, then breakdowns, then inbetweens, reviewed with onion skin.

## 10. Banned
Polygon-built characters; capsule extras; one bust reused across shots; paper grain or noise as the only texture;
flat corporate explainer icons; AI-garbled lettering; 3D render look; glossy AI skin; slideshow transitions; a camera
move on a still picture presented as an animated shot.
