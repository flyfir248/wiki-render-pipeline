# Twelve grapes Short (31 Dec), Buffett method: laptop steps
Folder: D:\BlenderWorkspace\01_PROJECTS\KritaShorts\b2d_twelvegrapes  (tools\ = code, proj\ = spec + narration)
Python: the kokoro venv python (numpy, opencv, pillow).
1. Krita paint programs (no preview PNGs):
   set B2D_MODE=ops & set B2D_OUT=D:\BlenderWorkspace\01_PROJECTS\KritaShorts\b2d_twelvegrapes\proj\shots & set UPROJ=D:\BlenderWorkspace\01_PROJECTS\KritaShorts\b2d_twelvegrapes\proj
   python tools\uf.py          -> proj\shots\s01..s10\*.ops.json + shot.json (s10 borrows s01)
1b. Split heavy layers so Krita never stalls (any layer over 380 ops becomes <layer>_b, _c ... stacked in place):
   python tools\split_heavy.py proj\shots 380
2. Paint (one job, take render.lock; heat gate):
   set K2D_REPO=...\b2d_twelvegrapes\proj & set K2D_OUT=...\b2d_twelvegrapes\proj\painted
   python D:\BlenderWorkspace\04_PIPELINES\krita2d\paint_scene.py s01 s02 s03 s04 s05 s06 s07 s08 s09 
3. Final cut (captions, hook, emphasis, DRAMATIZATION tag, sound):
   python tools\make_short.py proj\spec.json final   -> proj\exports\proj-twelvegrapes-b2d_9x16_<date>.mp4 + _sheet.jpg
   Check every shot prints "density ... ok" in proj\make_short.log.
