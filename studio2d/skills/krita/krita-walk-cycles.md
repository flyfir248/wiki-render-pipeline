# Krita walk cycles

Sources: Krita 5.3 manual, *Animation with Krita* (walk cycle tutorial; transform masks for moving a cycle).

## 1. What it does
A looping walk (a step for each foot) that can play in place and be moved through a scene.

## 2. Why it matters
V1's walkers were still drawings sliding with a bob. A real cycle gives weight and personality (Warren's "quick eager walk").

## 3. Interface (as in the manual's tutorial)
- Window > Workspace > Animation; layers `environment` and `walkcycle`; ground line with the Straight Line tool.
- Use **Create Duplicate Frame** (not Blank) to start each new drawing from the last; onion skin on (previous red, next green).
- Copy Keyframes / Paste Keyframes from the right-click menu to repeat the cycle; colour labels for extremes/inbetweens.
- The tutorial plays at a low frame rate first (it sets 4 fps) to check poses, then speeds up.
- Moving the cycle: group the layer, add a transform mask, key position in Animation Curves; the manual suggests guides at foot-contact points so the feet don't slide.

## 4. Tools and dockers
Timeline, Onion Skin, Animation Curves, Transform mask, guides.

## 5. Workflow
1. Contact pose (left foot forward), passing pose, contact (right forward), passing: the 4 keys of a 2-step cycle.
2. Add down (lowest, weight) and up (highest) poses: 8 drawings.
3. Timing: a natural adult walk is about one step per half second; a child eager walk is quicker (e.g. 10-11 frames per step on twos and ones mixed).
4. Overlap: arms opposite to legs, a slight head bob with a delay, cap/cowlick and braces follow through.
5. Loop test: the last drawing flows into the first.
6. Move through the scene: stride length x steps per second = travel speed; key the transform mask linearly (walks move at constant speed) and check feet against guides.

## 6. Shortcuts
Straight Line tool and guides: no defaults verified here. Frame keys: studio profile (see timeline doc).

## 7. Buffett example
Exercise A: child Warren walks along the 1940 street carrying the six-bottle carrier; bottles clink-jiggle a frame
after each contact; the carrier swings opposite to his stride.

## 8. Common mistakes
Sliding feet; both arms swinging the same; no up/down; a cycle too fast for the character's mood; moving the whole
layer with ease-in/out (walks are constant speed once started).

## 9. Exercise
Exercise A: 5 s, child Warren walk cycle (8 drawings on twos) moved across the Exercise E background with parallax.

## 10. Quality standard
Feet lock to the ground on contact frames (zero slide within 2 px at 960x540); the loop has no hitch; weight readable.
