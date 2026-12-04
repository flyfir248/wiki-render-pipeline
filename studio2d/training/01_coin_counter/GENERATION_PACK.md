# EX01 generation pack (option A)

Use one image model for the whole exercise (ChatGPT image generation is assumed; the prompts also work in Midjourney
with the reference images as style/character references). **Landscape 3:2 or 16:9, the largest size available.**
Save each result into `D:\BlenderWorkspace\01_PROJECTS\studio2d\ex01_coin_counter\gen_in\` with the file name given.
Generate 2-4 options per step; keep all of them (I pick and repaint). Do the steps in order: later steps attach earlier results.

**Always attach:** `ref1` and `ref2` (your two original style illustrations). From G1 on, also attach the approved
model sheet `G0_model_sheet.png`.

## STYLE BLOCK (paste at the start of every prompt)
> Hand-painted 2D editorial illustration in gouache and dry brush, matching the attached style references exactly:
> big confident colour shapes with two or three values each, painted edges (soft where form turns, crisp where it meets
> a contrasting shape), visible brush direction following the form, coloured-pencil texture in shadows and fabric, warm
> low sunlight against blue-grey shadows, expressive slightly caricatured but anatomically believable faces and hands,
> background lighter and softer than the character. Not 3D, not photographic, not vector, not anime, no glossy skin,
> no outlines around everything, no text or lettering anywhere.

## G0 · Model sheet, Warren age 10 → `G0_model_sheet.png`
Attach: ref1, ref2.
> [STYLE BLOCK] Character model sheet of one boy, Warren, age 10, Omaha 1940, on a plain warm off-white background.
> Top row: full body turnaround, front view, three-quarter view, side view, all standing relaxed, same scale.
> Bottom row: six heads in three-quarter view facing right: neutral, concentrated (brows knitted, eyes down), counting
> (lips slightly parted), surprised (brows high, eyes wide), small lopsided smile, big smile with crinkled eyes.
> Design: head about one fifth of his height; large ears set low that stick out; long straight nose with a soft rounded
> tip; thick expressive brown eyebrows set high above small bright slightly hooded eyes; wide mouth whose smile lifts
> higher on his left side; brown hair combed back from a side part on his left with a cowlick sticking up at the crown;
> slim; cotton shirt in warm cream with sleeves rolled to the elbow, dark brown braces, knee-length brown wool shorts,
> knee socks, scuffed brown shoes. Same boy in every drawing.

Check before approving: ears, nose, brows, side part, cowlick, the lopsided smile; same boy across all views.

## G1 · Master key frame K1 → `G1_K1_master.png`
Attach: ref1, ref2, G0 (approved), `refs/layout_guide_clean.png` (composition guide).
> [STYLE BLOCK] Cinematic 16:9 frame following the attached composition guide exactly. A 1940 Omaha family kitchen at
> about 5 pm in autumn. The boy from the attached model sheet sits at a worn wooden kitchen table, seen from slightly
> above table height, three-quarter view facing right, looking down at his cupped hands. He holds both hands cupped
> together just above the table, full of copper and silver coins. Low warm sunlight comes through a window with gingham
> curtains on the left and makes a light shaft with dust across the table; cool blue-grey shadows on the right. On the
> table: a ledger with a pencil on the right, a small green tin savings bank on the left, a glass of milk, a folded
> newspaper, two packs of chewing gum. Behind him: a wooden chair back, a shelf with glass jars, a cream enamel icebox at
> the right edge, a round wall clock, a calendar with no readable text, patterned wallpaper. Out-of-focus jar edge in the
> lower left foreground. His face shows calm focus. His hands are clearly drawn with all fingers.

## G2 · Clean plate → `G2_clean_plate.png`
Attach: G1 (chosen). Use the image-edit mode.
> Edit this image: remove the boy completely and all the coins. Keep the camera, the room, the table, every prop, the
> light and the painting style exactly the same. Where the boy was, show the empty wooden chair and the wall, wallpaper
> and shelf behind him. Do not change anything else.

## G3-G8 · Key poses (edits of G1) → `G3_K2.png` ... `G8_K7.png`
Attach: G1 (chosen) and G0. Edit mode. Start each prompt with:
> Edit this image. Keep the camera, room, lighting, props, painting style and the boy's design exactly the same. Change
> only his hands, face expression and the coins as follows:

| File | Key | Change |
|---|---|---|
| `G3_K2.png` | K2 f20 | His hands have just opened and pulled back slightly, palms down, fingers relaxed; six coins lie scattered on the table in front of him (three copper pennies, two nickels, one dime), one coin still on its edge; his eyes follow the coins. |
| `G4_K3.png` | K3 f60 | His right index finger slides one coin across the table toward a small stack of pennies; left hand rests flat at the table edge; lips slightly parted as if silently counting; eyes on the moving coin. Three small piles are starting to form. |
| `G5_K4.png` | K4 f124 | Three neat small piles of coins (pennies, nickels, a dime) in a row; both hands rest still beside them; brows knitted in concentration, eyes looking at the piles. |
| `G6_K5.png` | K5 f164 | Right index finger touches the top of the middle pile; head nodded slightly forward; mouth forming "two". |
| `G7_K6.png` | K6 f204 | Hands still beside the piles; his head lifts a little, eyebrows high, eyes wide with surprised delight, looking at the piles. |
| `G8_K7.png` | K7 f250 | A small lopsided smile, higher on his left side, cheeks lifted, eyes crinkled; both hands cupped around the three piles, drawing them toward him. |

## G9 · Expression sheet at the shot angle → `G9_expressions.png`
Attach: G1, G0.
> [STYLE BLOCK] Expression sheet of the boy's head from the attached frame, exactly the same angle (three-quarter facing
> right, looking slightly down), same lighting from the left, same scale, on a plain warm background, 3 columns x 3 rows:
> neutral looking down; eyes looking left; eyes looking right; concentrated with knitted brows; lips parted saying "oh";
> lips saying "ee"; brows high surprised; small lopsided smile (higher on his left); eyes closed (blink).

## G10 · Hand sheet → `G10_hands.png`
Attach: G1, G0.
> [STYLE BLOCK] Hand study sheet of the boy's hands from the attached frame, same camera angle (seen from slightly above
> a table), same warm light from the left, same rolled cream shirt cuffs, on a plain warm background, 4 x 3 grid:
> both hands cupped holding coins; hands opening (palms down) as coins fall; right hand index finger pushing a coin;
> right index finger lifted before a push; right index finger tapping the top of a coin stack; right hand relaxed flat;
> left hand flat at a table edge; left hand relaxed half-curled; both hands cupped around three coin stacks; right hand
> picking up a single coin between thumb and finger; right hand open palm up; left hand resting on a ledger.
> Child proportions, all fingers clearly drawn, knuckles and nails visible.

## G11 · Coins and props → `G11_props.png`
Attach: G1.
> [STYLE BLOCK] Prop sheet on a plain warm background, same light from the left: 1940s United States coins seen from
> slightly above at a low table angle: copper pennies, silver nickels, a silver dime, each alone, one on its edge, and
> stacks of 2, 3, 4 and 5 coins; no readable lettering. Also: a small green tin savings bank, a ledger with a pencil.

## After generating
Tell me in the thread which files are in `gen_in/`. I approve G0 first; if the boy drifts from the bible I'll tell you
exactly what to regenerate.
