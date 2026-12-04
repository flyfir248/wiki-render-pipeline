# Krita rendering and hand-off

Sources: Krita 5.3 manual, *Render Animation*, *Import Animation*, *Audio for Animation*.

## 1. What it does
**File > Render Animation...** writes a PNG image sequence and/or a video. Krita always renders a PNG sequence first
and then encodes; video needs FFmpeg (since 5.2 a partial FFmpeg is bundled: WebM, Matroska, OGG containers;
AV1, VP9, VP8, H.264 via openH264, Theora; an external FFmpeg is optional).

## 2. Why it matters
Shots leave Krita as image sequences for compositing (`compose2d.py`) and the edit. Getting range, numbering, alpha
and frame rate right avoids re-renders on a heat-limited laptop.

## 3. Interface (dialog)
- General: **First Frame**, **Last Frame** (taken from the timeline selection).
- Export as Image Sequence: File Format (PNG enforced), Image Location, **Base Name** (number suffix per frame), **Start numbering at**, **Only Unique Frames** (writes keyframes only; off for compositing so every frame exists).
- Export as Video: Width, Height, FPS (above 1920 px or 30 fps is "not widely supported" and may fail), Filter (Bicubic), Render As (format options), Video Location, **Include Audio**, FFmpeg path (optional since 5.2).
- Transparency renders as black in video: add an opaque bottom layer for previews.
- Windows MP4 tip from the manual: choose the "baseline" profile if Windows players refuse the file.
- External FFmpeg on this laptop: `C:\ProgramData\chocolatey\bin\ffmpeg.exe` (already used by the pipeline).

## 4. Tools and dockers
Render Animation dialog, Timeline (range), Audio menu, File > Import Animation Frames (for bringing sequences back), File > Incremental Backup.

## 5. Workflow
1. Preview: select the range, Render As MP4 (H.264) at 960x540 24 fps with audio for a quick check.
2. Final per layer group: hide everything except one compositing layer group (e.g. `HERO`), export a PNG sequence with alpha (no opaque bottom layer) to `shots/<shot>/out/HERO_####.png`; repeat for FG and MID if they animate. Static BG plates export as a single PNG (File > Export).
3. Keep "Only Unique Frames" **off** for compositing sequences.
4. The compositor reads sequences as `frames` layers at 24 fps (`fps: 24` in the manifest) for timing parity.
5. Import Animation Frames (File > Import Animation Frames: Add images, ordering, Start at, Step; e.g. Step 2 to place drawings on twos) to bring generated or redrawn keys into a shot.

## 6. Shortcuts
None listed for Render Animation. Save incremental version **Ctrl+Alt+S** (default).

## 7. Buffett example
Exercise C renders `HERO_0000.png`-`HERO_0119.png` (hands, coins, head) over a single `table_bg.png`; the compositor adds
lamp flicker and dust and a 2% push-in.

## 8. Common mistakes
- Rendering video straight from Krita as the final (no compositing, no edit, black transparency).
- Leaving "Only Unique Frames" on and breaking frame counts.
- Rendering at a different FPS from the document.
- Several renders at once on the laptop (heat).

## 9. Exercise
Render Exercise C twice: a preview MP4 with audio, and per-group PNG sequences; composite them with `compose2d.py` and compare.

## 10. Quality standard
Frame count = shot length x 24; alpha clean (no halos); filenames zero-padded and consecutive; renders one at a time, logged.
