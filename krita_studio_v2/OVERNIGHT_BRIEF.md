# Overnight brief: Krita Shorts v2 pipeline (laptop run, until 08:00 IST)

Goal: finish publish-ready Shorts for the 14:00 UTC slots in date order, starting 15 Dec:
1. 15 Dec: proj/coober_pedy_v2 (spec ready)
2. 16 Dec: proj/lake_natron (spec ready)
3. 17 Dec Wright brothers, 18 Dec Kola, 19 Dec Pando, 20 Dec Seed Vault: write the spec from SCRIPTS_dec16-20.md, using the two specs above as templates.
4. If there is still time: 21 Dec onward, from plan.md. Fact-check every number on Wikipedia first. If a fact can't be checked, leave it out.

## Hard rules
- Everything stays on D:. Caches and venvs: D:\BlenderWorkspace\09_CACHE. Never write to C:.
- One render job at a time: create D:\BlenderWorkspace\09_CACHE\render.lock before ComfyUI generation, Krita painting or compositing, and delete it after. Treat a lock older than 3 h as stale.
- Heat: if the GPU is above 83 °C, wait until it drops below 70 °C. paint_scene.py already has a heat gate; for ComfyUI, sleep 20 s between images.
- Style: the Weird But True style skill v1.2 rules for density, safe zones and the first second, in the Krita 2D painted look the user chose. The skill's section 3A five-layer dressing plan is the spec itself (BG, MID cluster, HERO, FG, ATMO). Every shot must print "density ... ok" for both first and last frames before the Short counts as done.
- Upload nothing. Exports stay in exports/ for the user to review.
- Never use any password, token or GitHub secret.
- If the user says pause, stop after the current image or layer and wait.

## Setup (once)
- Start ComfyUI: 04_PIPELINES\comfyui\start_comfyui.bat (--lowvram, 127.0.0.1:8188). Check the model filenames in ComfyUI\models\checkpoints, controlnet and ipadapter, and set COMFY_CKPT, COMFY_CN_POSE and COMFY_CN_LINE to match. Do NOT set COMFY_FAKE.
- Python: use the kokoro venv python (it has numpy, opencv, PIL and kokoro). Set KOKORO_DIR=D:\BlenderWorkspace\09_CACHE\kokoro.
- Krita painter: set PAINTER to krita2d paint_scene.py (as in v1), with K2D_REPO=<project folder>.

## Per Short (run from the project folder)
    python mkspec.py
    python ..\..\studio\make_short.py spec.json tts
    python ..\..\studio\make_short.py spec.json chars      (skip if there are no characters)
    python ..\..\studio\make_short.py spec.json gen        (resumable; skips existing raw/*.png)
    python ..\..\studio\make_short.py spec.json ops
    python ..\..\studio\make_short.py spec.json animatic   (QC gate: density lines, check timing)
    python ..\..\studio\make_short.py spec.json paint      (Krita brush engine, resumable)
    python ..\..\studio\make_short.py spec.json final      -> exports/<project>_9x16_<date>.mp4 + _sheet.jpg

## QC before moving on (look at the contact sheet and frames)
- Model sheets: is the character the same across front/34/side/back? If not, change the seed and regenerate (overnight they count as auto-approved; the user reviews in the morning).
- Gen: reject any image with text or letters, extra limbs, a photographic look, or an off-model character. Delete raw/<sid>/<name>.png and rerun gen with a new seed (layer key 'seed').
- Keyed layers: if the grey background hasn't fully keyed out, raise the tolerance or regenerate.
- Final: hook readable in the first second; captions inside the safe band; no caption over a face; emphasis tag readable; the DRAMATIZATION tag on reenacted shots; 25 to 45 s; audio not clipping.
- Log each step to <project>\make_short.log and to KritaShorts\OVERNIGHT_LOG.md (what was done, timings, rejects).

## Writing a new spec (17 Dec onward)
- Copy lake_natron/mkspec.py (for no people) or coober_pedy_v2/mkspec.py (with characters).
- About 1 shot per line, 9 to 13 shots. s01 is the hook image. The last shot loops back to s01 (borrow its layers).
- Every shot needs a BG with 4 or more objects, a keyed MID cluster prompt that lists 6 objects (medium) or 8 (wide), one HERO (character or subject prop), an FG, and 2 or more atmo. Close shots need MID 3 or more.
- Characters: describe the costume concretely in 'desc'. Use pose names from studio/pose.py.
- Camera: every shot moves (push, pull, pan or crane). Vary direction between neighbouring shots.
- Emphasis: one per shot at most, from the SCRIPTS file.
