# Exercise 1: The Coin Counter (benchmark shot)

Option A (owner decision, 4 Dec 2026): drawings originate as image-model illustrations made with the locked model
sheet and the two original reference illustrations attached; everything after that is done in Krita.
Rules: STYLE_BIBLE.md, ANIMATION_STANDARDS.md, QUALITY_CONTROL.md in `studio2d/`; channel style skill 3A.

## 1. Storyboard

**Shot:** EX01, single continuous shot, 11.0 s = **264 frames at 24 fps**. Medium shot (density row "medium").
**Place and time:** the Buffett family kitchen, Omaha, Nebraska, autumn 1940, about 5 pm. Warren is 10.
**Idea:** a boy who treats a handful of coins as serious business; the smile at the end is the first sign of the man.
**Camera:** locked for 7 s (the hands must read), then a slow 4 s push-in to 92% centred between face and hands as
he looks up at the total (motivated by the emotional beat). The camera never moves while the hands act.
**Light:** low sun through the window, screen left, warm `#F2C27A`; cool fill from the room `#6F8299`; a sun shaft
with dust crosses the table. Rim light on his left ear and cheek.
**Sound:** kitchen ambience (clock tick, distant street, a radio murmur in another room), coins: pour (f8-20),
slides (each push), clicks on stacking, soft taps on the recount; no music in the test.
**Narration:** none for the benchmark (it must read on mute).

| # | Frames | Seconds | Beat (what the audience sees) | Face | Hands / props | Camera |
|---|---|---|---|---|---|---|
| 1 | 0-8 | 0.0-0.3 | Warren holds his cupped hands over the table, coins inside; a tiny anticipation dip | eyes on hands, lips pressed | cupped hands rise 1 cm (anticipation) | locked |
| 2 | 8-24 | 0.3-1.0 | He opens his hands; coins tumble and scatter (6 coins: 3 pennies, 2 nickels, 1 dime) | eyes follow the coins | hands open and pull back; coins on ones | locked |
| 3 | 24-40 | 1.0-1.7 | Settle: one coin spins and falls flat; he leans in | brows lift slightly, eyes track the spinner | hands settle flat; L hand to table edge | locked |
| 4 | 40-112 | 1.7-4.7 | Sorting: R index finger slides coins one at a time into three piles (pennies, nickels, dime); 4 pushes of ~18 f | lips silently count (one, two, three, four), eyes lead each coin by 2-4 f | each push: lift (2 f), slide (eased, 8 f), click and settle (4 f); stacks grow | locked |
| 5 | 112-140 | 4.7-5.8 | **Pause.** He stops and looks over the three piles | eyes dart pile 1, 2, 3; brows knit (concentrated); a blink | hands still, a finger lifts and hovers (moving hold) | locked |
| 6 | 140-188 | 5.8-7.8 | Recount: taps the top of each pile, small nod per tap | mouth "one... two... three" | 3 taps on twos, tap contact on ones | locked |
| 7 | 188-212 | 7.8-8.8 | The total lands: anticipation dip of the brows, then they lift; eyes widen | surprise-delight build | hands freeze (hold with breath) | push-in starts (ease-in) |
| 8 | 212-264 | 8.8-11.0 | A lopsided smile grows on his left side; cheeks rise; eyes crinkle; he gathers the piles toward him | smile, blink at f236 | both hands cup around the piles and slide them closer | push-in continues, eases out at 264 |

Hold at the end: last 8 frames keep breathing and the cowlick settles.

## 2. Locked character reference (to generate first, then approve)
Child Warren, age 10, per `buffett2d/docs/character_bible.md`: head about 1/5.2 of height; big ears set low that
stick out; long straight nose with a soft rounded tip (smaller than adult); thick expressive brows set high; small
bright slightly hooded eyes that crinkle when he smiles; wide mouth, smile lifts higher on his left (screen right in
a front view); brown hair `#7A4A2A` combed back from a side part on his left, cowlick at the crown; cotton shirt
`#E9DCC2` with rolled sleeves, braces; skin `#F0B48C`, shadow `#C9805F`, cheeks `#E88A6E`.
Deliverable: `refs/warren_child_model_sheet.png` (approved) = generation G0 below.

## 3. Background and props (generated, then repainted)
- **BG plate:** the kitchen without Warren and without coins: window with gingham curtains (left), sun shaft, shelf with jars, enamel icebox (right edge), calendar (blank), wall clock, wooden table with worn edges, milk glass, ledger and pencil, a green tin savings bank, a chair back behind him.
- **Five-layer dressing plan (medium shot; minimum FG 1, HERO 1, MID 6, BG 3, ATMO 2):**
  - FG: out-of-focus jar edge lower left; the near table edge.
  - HERO: Warren, his hands, the six coins and three piles.
  - MID: ledger with pencil, tin savings bank, milk glass, folded newspaper, two gum packs, the table lamp (off), chair back.
  - BG: window with curtains and a glimpse of a neighbour's house and elm, shelf with jars, icebox, wall clock, calendar, wallpaper pattern.
  - ATMO: dust in the sun shaft; curtain moving in a draught; (sound only) clock tick.

## 4. Layer separation plan (Krita, bottom to top)
| Layer / group | Content | Source | Motion |
|---|---|---|---|
| `BG_plate` | room, window, shelf, icebox | G2 clean plate, repainted | push-in only (compositor) |
| `BG_curtain` | curtain on the right of the window | cut from G2 | transform mask Warp sway, 3 s loop |
| `HERO_body` | torso, shoulders, arms to the elbow, chair back | cut from keys, repainted, overlaps painted under sleeves | breathing: transform mask scale 0.6% on a 3.5 s cycle |
| `HERO_head` group | `head` (skin, ears, nose, hair mass), `hair_cowlick`, `brows`, `eyes` (whites), `pupils` (inherit alpha), `lids`, `mouth` | keys + G9 expression sheet | frame-by-frame (on twos), pupils/brows also small transform moves |
| `TABLE` | table top and near edge (in front of the lower torso) | G2 | static |
| `MID_props` | ledger, pencil, bank, milk glass, newspaper, gum | G2 / G11 | static (milk glass highlight shimmer optional) |
| `COINS` | one layer per coin + pile layers | G11 coin sheet, repainted | transform masks per coin (slides, ones on impacts); pile layers swap drawings as coins land |
| `HAND_L`, `HAND_R` | forearm cuff to fingertips | keys + G10 hand sheet | frame-by-frame on twos (ones on taps and the coin pour); fingers redrawn, not warped |
| `FG_jar` | blurred jar edge | G2 or painted | static, slight parallax in push-in |
| `ATMO` | dust, light shaft glow | compositor | particles |

## 5. Animation breakdown
**Key poses (blue labels, from the generated key frames):**
K1 f0 cupped hands full of coins · K2 f20 hands open, coins scattered · K3 f60 finger mid-push, "two" · K4 f124 pause,
concentrated · K5 f164 tap middle pile · K6 f204 total lands, brows up · K7 f250 lopsided smile, hands around piles.
**Breakdowns (green):** f8 (anticipation top), f32 (spinner coin falls), f46/f82/f100 (push lifts), f140 (finger
lifts for recount), f196 (brow dip), f228 (smile half).
**Inbetweens (yellow):** on twos for hands and face; on ones for coin impacts (f14-24), each tap contact, the blink.
**Secondary:** cowlick follows head moves by 2-3 f; sleeve folds change on the big hand moves; breathing; curtain.
**Method per element:** hands and face redrawn per drawing (frame-by-frame; generated keys + hand/expression
sheets as source, repainted in Krita); coins on transform masks with ones on impacts; body breathing and curtain on
transform masks; push-in, dust and grade in the compositor.
**Drawing count estimate:** hands ~70 drawings, face ~40, coins ~24 positions + 9 pile states.

## 6. Generation pack (owner generates; one step at a time; prompts in GENERATION_PACK.md)
G0 model sheet → approve → G1 master key K1 → approve → G2 clean plate (edit of G1) → G3-G8 keys K2-K7 (edits of
G1) → G9 expression sheet → G10 hand sheet → G11 coin and prop sheet. Save outputs into `gen_in/` with the given names.

## 7. Krita project
`kra/ex01_coin_counter.kra`: 1920x1080, 24 fps, 264 frames, layers above with animated layers pinned to the timeline,
keys labelled blue, studio label colours, reference set (model sheet + both style references + layout guide).
Rough pass at 960x540 (`kra/ex01_rough.kra`) first, final at 1920x1080.

## 8. Deliverables (owner's list) and status
1 storyboard: this file + `refs/layout_guide_*.png` · 2 locked character reference: G0 · 3 BG and props: G2, G11 ·
4 layer plan: section 4 · 5 animation breakdown: section 5 · 6 Krita project with frames · 7 rendered video ·
then a critical evaluation against the references. No automatic move to Exercise 2.
