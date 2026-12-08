# Snake Island Short (2 Jan), Buffett method: laptop steps
Folder: D:\BlenderWorkspace\01_PROJECTS\KritaShorts\b2d_snakeisland  (tools\ = code, proj\ = spec + narration)
Python: the kokoro venv python (numpy, opencv, pillow).
1. Krita paint programs (no preview PNGs):
   set B2D_MODE=ops & set B2D_OUT=D:\BlenderWorkspace\01_PROJECTS\KritaShorts\b2d_snakeisland\proj\shots & set QPROJ=D:\BlenderWorkspace\01_PROJECTS\KritaShorts\b2d_snakeisland\proj
   python tools\qf.py          -> proj\shots\s01..s11\*.ops.json + shot.json (s11 borrows s01)
1b. Split heavy layers so Krita never stalls (any layer over 380 ops becomes <layer>_b, _c ... stacked in place):
   python tools\split_heavy.py proj\shots 380
2. Paint (one job, take render.lock; heat gate):
   set K2D_REPO=...\b2d_snakeisland\proj & set K2D_OUT=...\b2d_snakeisland\proj\painted
   python D:\BlenderWorkspace\04_PIPELINES\krita2d\paint_scene.py s01 s02 s03 s04 s05 s06 s07 s08 s09 s10
3. Final cut (captions, hook, emphasis, DRAMATIZATION tag, sound):
   python tools\make_short.py proj\spec.json final   -> proj\exports\proj-snakeisland-b2d_9x16_<date>.mp4 + _sheet.jpg
   Check every shot prints "density ... ok" in proj\make_short.log.
