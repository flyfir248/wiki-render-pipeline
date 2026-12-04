# Krita storyboarding

Sources: Krita 5.3 manual, *Storyboard Docker*, *Animation with Krita* (planning and Import Animation Frames).

## 1. What it does
The Storyboard Docker turns the animation timeline into a list of scenes (we use one storyboard "scene" per shot):
each with a thumbnail (its first keyframe), name, duration in seconds and frames, and any number of comment fields.
It exports to PDF or SVG.

## 2. Why it matters
V1's storyboard was a table. Drawn boards force the decisions the critique asks for: composition, action over time,
camera, sound, transition. Timed boards are also the animatic.

## 3. Interface
- Toolbar: **Export** (PDF or SVG), **Comment** menu (add, delete, rename, show/hide and reorder comment fields; fields apply to all scenes), **Lock** (freezes thumbnails, comments, durations, ordering), **Arrange** (View: Thumbnail Only / Comments Only / All; Mode: Row / Column / Grid).
- Scene header: Frame Number (read-only start frame), Name (double-click, Enter), Duration in Seconds, Duration in Frames, Thumbnail (edit on canvas), Add Item (adds a 1-frame scene after), Delete Item (duration goes to the previous scene; keyframes are not deleted).
- Right-click: Add Scene After / Before, Remove Scene. Drag to reorder.
- Tip from the manual: with several layers, enable Auto Frame mode so edits key the current layer at the scene's time.
- Export: rows/columns per page, page size and orientation, or an SVG template (a default ships with Krita).

## 4. Tools and dockers
Storyboard, Animation Timeline (playback of boards as an animatic), Audio menu (load the scene narration), brushes for sketching (`c) Pencil-2`, `b) Basic-5 Size`).

## 5. Workflow
1. One `.kra` per film scene at 960x540, 24 fps.
2. Add comment fields once: **Narration**, **Action**, **Animation**, **Camera**, **Layers**, **Lighting**, **Sound**, **Transition** (mirrors templates/shot_spec.json).
3. Add a scene per shot; sketch the key composition on its first frame; add extra keyframes inside a scene for camera end-frames or action beats.
4. Load the narration WAV (Audio menu > Load Audio File; WAV, FLAC, OGG, MP3; Krita stores only the path). Set durations by scrubbing (there is no waveform; pre-mark line timings from the WAV).
5. Play the whole scene: that is the animatic. Export PDF for review and render the animatic (krita-rendering.md).
6. Lock the board after approval.

## 6. Shortcuts
None specific to the Storyboard Docker are listed by the manual. Name/comment fields: double-click to edit, Enter to commit.

## 7. Buffett example
`boards/F_childhood.kra`: six scenes F1-F6 from TRAINING_ROADMAP.md, each with the Action field written as verbs over
time ("eyes flick to the cooler (f6), head follows (f14), steps toward the window (f30-60)").

## 8. Common mistakes
- Boards that show only "what is in the frame" without the action.
- Deleting a storyboard scene expecting its drawings to go (keyframes stay; clean up deliberately).
- Moving the narration file after loading (Krita warns; reload it).

## 9. Exercise
Board the 60 s sequence (Exercise F) with all eight comment fields filled, timed to the narration; export PDF.

## 10. Quality standard
Every board has an action verb, a camera note and a transition; the animatic plays to the narration with no shot
lacking an action; 4-7 shots per minute.
