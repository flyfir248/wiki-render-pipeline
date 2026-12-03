import sys, re, json, wave, numpy as np
sys.path.insert(0, '/home/user/FacelessYT')
from fyt.tts import spoken_sentences, join_spoken, estimate_spoken
from kokoro_onnx import Kokoro
m = Kokoro('/home/user/kokoro/kokoro-v1.0.onnx', '/home/user/kokoro/voices-v1.0.bin')
SR = 24000; R = '/home/user/wiki-render-pipeline/buffett2d/audio/narration'
out = {}
for n in range(1, 10):
    lines = [l.strip() for l in open(f'{R}/s{n}.txt') if l.strip()]
    parts, t, timing = [], 0.0, []
    for li, line in enumerate(lines):
        for pairs in spoken_sentences(line):
            sp = join_spoken(pairs)
            if not re.search(r'\w', sp): continue
            a, sr = m.create(sp, voice='am_michael', speed=1.05, lang='en-us')
            timing.append([round(t, 3), round(t + len(a) / SR, 3), ' '.join(w for w, _ in pairs) if isinstance(pairs[0], tuple) else sp])
            parts.append(a.astype(np.float32)); t += len(a) / SR
            parts.append(np.zeros(int(0.22 * SR), np.float32)); t += 0.22
        short = len(line.split()) <= 3
        gap = 0.9 if short else 0.45
        parts.append(np.zeros(int(gap * SR), np.float32)); t += gap
    a = np.concatenate(parts)
    pcm = (np.clip(a, -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(f'/home/user/b2d/audio/s{n}.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
    out[n] = dict(duration=round(t, 2), sentences=timing); print(n, round(t, 1), flush=True)
json.dump(out, open('/home/user/b2d/audio/timing.json', 'w'), indent=1)
print('total', round(sum(v['duration'] for v in out.values()), 1))
