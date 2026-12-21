# Holiday On This Day Shorts, 15 Dec 2026 to 4 Jan 2027

One Short a day, public at 18:30 UTC (midnight IST). The 3D clips are rendered in a cloud container with Three.js in
the Weird But True style (`.claude/skills/weird-but-true-visual-style/SKILL.md` v1.2). The laptop only assembles and
uploads them, one job at a time, with `scripts/holiday_shorts.py`.

## What is here

- `pages/`: one Three.js page per Short. Each page starts with the facts it was checked against and a five-layer
  dressing plan per shot (SKILL.md 3A), written before the scene was built. Shared helpers: `wbt_common.js` (sky,
  light, ground), `wbt_hol.js` (people, crowds, props), `wbt_room.js` (interiors). The kit itself is
  `.claude/skills/weird-but-true-visual-style/test-scene/wbt_kit.js`; copy it next to the pages before rendering.
- `scripts/`: the narration scripts (`<date>-<name>.json`, the `fyt.studio` Script model). They are kept out of
  `content/studio/short/` so the Actions `fill` job never picks them up.
- `tools/`: the render loop used in the cloud.
  - `stills.sh page.js outdir "S1 S2"`: frames 0, 105 and 209 of each shot, the density gate and walker path check.
  - `qcs.sh outdir "S1 S2"`: `wbt_frame_qc.py` (short profile) on those stills.
  - `finals.sh page.js outdir "S1 S2"`: 210 frames per shot, encoded to mp4, sampled QC to `S.qc.log`.
  - `queue.sh`: renders the sets listed in `queue.txt`, one at a time.
  - `emptymap.py out.jpg f1.jpg ...`: shows where the QC sees empty areas.
  - `package.py` / `pack.sh NAME PAGE SCRIPT OUTDIR`: checks every clip's QC log is clean and the script loads, then
    writes the shot-set folder (clips, `manifest.json`, `thumb.jpg`, script, page and helpers).

## Laptop side

The packaged folders are copied to `assets/blender/<name>/` on the laptop (not committed: they hold the mp4s). Then:

```
python scripts/holiday_shorts.py --list      # which sets are on disk, made or uploaded
python scripts/holiday_shorts.py --max 6     # make and upload the next six as scheduled private videos
```

The script takes `09_CACHE/render.lock` first and stops if another job (for example a Krita run) holds it.

## Status

| Date | Set | State |
|---|---|---|
| 15 Dec | pisa-lean | on the laptop |
| 16 Dec | gemini-jingle-bells | on the laptop |
| 17 Dec | wright-first-flight | on the laptop |
| 18 Dec | piltdown-hoax | on the laptop |
| 19 Dec | jules-rimet-stolen | on the laptop |
| 20 Dec | ebr-four-bulbs | on the laptop |
| 21 Dec | first-crossword | on the laptop |
| 22 Dec | coelacanth-found | on the laptop |
| 23 Dec | voyager-nonstop | on the laptop |
| 24 Dec | earthrise | on the laptop |
| 25 Dec | christmas-truce | on the laptop |
| 26 Dec | curie-radium | on the laptop |
| 27 Dec | beagle-sets-sail | on the laptop |
| 28 Dec | lumiere-first-screening | on the laptop |
| 29 Dec | nikkei-peak | on the laptop |
| 30 Dec | storm-zeta | on the laptop |
| 31 Dec | times-square-ball | packed, not yet on the laptop |
| 1 Jan | ceres-found | packed, not yet on the laptop |
| 2 Jan | stardust-wild2 | packed, not yet on the laptop |
| 3 Jan | bitcoin-genesis | packed, not yet on the laptop |
| 4 Jan | spirit-lands | packed, not yet on the laptop |
