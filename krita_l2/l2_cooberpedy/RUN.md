# Coober Pedy Short (15 Dec), Level-2 hybrid package: laptop steps
Folder: D:\BlenderWorkspace\01_PROJECTS\KritaShorts\l2_cooberpedy   (tools\ = code, proj\ = spec, narration, shots)
Skin colours for the painter: set K2D_SKIN_FILE=proj\skin_colors.json and K2D_L2=1 (Level-2 painter settings) before painting.
Standard: Level-2 illustration (krita-illustration-standard). Environment plates are already painted (proj\shots\*\*.png).
Krita paints ONLY the character layers that have *.ops.json (8036 ops in total, already split at 380 ops per part).
Python: the kokoro venv python (numpy, opencv, pillow).
1. Do NOT regenerate shots (no tools\cp2f.py run): the plates are final cloud paintings.
2. Paint the characters (one job, take render.lock; heat gate):
   set K2D_REPO=D:\BlenderWorkspace\01_PROJECTS\KritaShorts\l2_cooberpedy\proj & set K2D_OUT=D:\BlenderWorkspace\01_PROJECTS\KritaShorts\l2_cooberpedy\proj\painted
   python D:\BlenderWorkspace\04_PIPELINES\krita2d\paint_scene.py s01 s02 s04 s05 s06 s07 s08 s10 s11 s13 s14 s15 
3. Final cut (captions, hook, emphasis, DRAMATIZATION tag, sound):
   python tools\make_short.py proj\spec.json final   -> proj\exports\proj-cooberpedy-l2_9x16_<date>.mp4 + _sheet.jpg
   Check every shot prints "density ... ok" in proj\make_short.log.
4. QC against the Level-2 checklist (hands, faces, folds, light, depth). If a Krita-painted character looks flatter than
   its cloud preview (proj\shots\<sid>\<layer>.png), say so in the report; do not upload anything.
