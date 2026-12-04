# Krita facial animation

Sources: ANIMATION_STANDARDS.md; Krita 5.3 manual (timeline, onion skin, audio: no waveform display).

## 1. What it does
Animates eyes, lids, brows and mouth for expression changes, blinks, eye darts and on-screen speech.

## 2. Why it matters
The critique: Warren's facial expressions are extremely limited (V1 had blink swaps and one smile). Faces carry
most of a documentary's emotion in close-ups.

## 3. Interface
Separate animated layers in the head group: `eyes_white`, `pupils`, `lids`, `brows`, `mouth`, plus the head drawing.
Inherit alpha on `pupils` above `eyes_white` keeps pupils inside the eye. Audio menu for the line; scrub to hear it.

## 4. Tools and dockers
Timeline, Onion Skin, Transform masks (pupil darts, small brow lifts), Brush.

## 5. Workflow
1. Expression keys from the approved expression sheet.
2. Transition: brows and lids lead, mouth follows 2-4 frames later; cheeks lift with a smile (squash).
3. Blinks: 1 frame half-closed, 1-2 closed, 1-2 opening (on ones for speed); blink on head turns and decisions.
4. Eye darts: 1-2 frames, pupils only; eyes lead head turns by 2-4 frames.
5. Lip sync (only when the character speaks on screen): mark syllables from the WAV first (Krita has no waveform), key mouth shapes A, E, O, M/B/P, F/V, rest on twos, 1-2 frames ahead of the sound.
6. Hold expressions with life: micro brow movement, a blink, breathing.

## 6. Shortcuts
None specific. Frame navigation via the studio profile.

## 7. Buffett example
Exercise C ending: he looks at the total — pupils down (dart), 6-frame hold, brows lift (anticipation dip first),
lids widen, then the lopsided smile grows on his left side over 8 frames, cheeks rise.

## 8. Common mistakes
Symmetric expressions; mouth moving with no brow change; blinking on a timer; lip-syncing every sound (over-articulated).

## 9. Exercise
Expression transition sheet: neutral to worried to relieved (the stock lesson), 4 s, child Warren close-up.

## 10. Quality standard
Each emotion readable on mute; brows and eyes lead; no feature drifts off model during transitions.
