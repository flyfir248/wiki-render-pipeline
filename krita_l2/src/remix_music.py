"""Add the original synthesised music bed (fyt.music) under an already-cut Short, video copied untouched."""
import sys, subprocess, wave, numpy as np
sys.path.insert(0, '/home/user/wiki-render-pipeline'); from fyt import music as M
src, out, mood, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
SR = 44100
a = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(a, '<i2').astype(np.float32) / 32768; N = len(x); tot = N / SR
mus = M.compose(tot + 1, energetic=True, seed=seed, mood=mood).mean(axis=1)[:N].astype(np.float32)
mus = np.pad(mus, (0, N - len(mus))); mus /= max(1e-6, np.abs(mus).max())
k = int(0.3 * SR); cs = np.cumsum(np.concatenate([np.zeros(k // 2 + 1, np.float32), np.abs(x), np.zeros(k, np.float32)])); env = (cs[k:k + N] - cs[:N]) / k
tt = np.arange(N) / SR; fade = np.clip(np.minimum(tt / 0.4, (tot - tt) / 0.8), 0, 1)
mix = x + mus * 0.22 * (1 - np.clip(env * 10, 0, 0.55)) * fade
mix = np.clip(mix / np.abs(mix).max() * 0.89, -1, 1)
w = out + '.wav'
with wave.open(w, 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
import os; os.remove(w)
sp = x[env > 0.03]; gap = mus * 0.22 * (1 - np.clip(env * 10, 0, 0.55))
print(out, round(tot, 2), 'voice rms', round(float(np.sqrt((sp ** 2).mean())), 3), 'music rms', round(float(np.sqrt((gap ** 2).mean())), 3))
