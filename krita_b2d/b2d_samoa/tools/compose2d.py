#!/usr/bin/env python3
"""2.5D painted-layer compositor for the Buffett documentary.

  python compose2d.py shot.json --out shot.mp4 [--stills]

Reads a shot manifest of painted layers (PNG with alpha, or flat chroma green #00B140 which is keyed out),
moves a parallax camera, animates layers along keyframed paths, swaps puppet frames (blink, mouth), adds
atmosphere (dust motes, drifting leaves, birds, light shafts, haze), prints the style-skill 3A density counts
for the first and last frame and writes an mp4. Pure numpy/OpenCV, CPU, one job at a time.
"""
import argparse, json, os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image

DENSITY = {'wide': dict(FG=2, HERO=1, MID=8, BG=5, ATMO=2), 'medium': dict(FG=1, HERO=1, MID=6, BG=3, ATMO=2),
           'close': dict(FG=0, HERO=1, MID=3, BG=1, ATMO=1)}

def load_rgba(path):
    im = Image.open(path)
    a = np.asarray(im.convert('RGBA'), np.float32) / 255.0
    rgb = a[..., :3]; r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    screen = ((g - np.maximum(r, b)) > 0.45).mean() > 0.01   # only a real green screen, never painted foliage or moss
    if (im.mode != 'RGBA' or a[..., 3].min() > 0.99) and screen:   # chroma key
        key = np.clip((g - np.maximum(r, b) - 0.12) * 5, 0, 1)
        alpha = 1 - key
        alpha = cv2.GaussianBlur(alpha, (0, 0), 0.6)
        g2 = np.minimum(g, np.maximum(r, b) + 0.02)   # despill
        rgb = np.dstack([r, g2, b]); a = np.dstack([rgb, alpha])
    a[..., :3] *= a[..., 3:4]  # premultiply
    return a

def interp(keys, t):
    """keys: [[t, v1, v2, ...], ...] with smoothstep easing between keys."""
    if not keys: return None
    if t <= keys[0][0]: return np.array(keys[0][1:], float)
    for k0, k1 in zip(keys, keys[1:]):
        if k0[0] <= t <= k1[0]:
            u = (t - k0[0]) / max(k1[0] - k0[0], 1e-6); u = u * u * (3 - 2 * u)
            return np.array(k0[1:], float) * (1 - u) + np.array(k1[1:], float) * u
    return np.array(keys[-1][1:], float)

class Atmo:
    def __init__(self, spec, W, H, dur, rng):
        self.s, self.W, self.H = spec, W, H; k = spec['kind']; n = spec.get('count', 60)
        self.p = rng.random((n, 6))
        if k == 'leaves' or k == 'birds': self.p[:, 2] = rng.random(n) * dur
    def draw(self, img, t):
        k, s, W, H = self.s['kind'], self.s, self.W, self.H
        col = np.array([int(s.get('color', '#FFE8B0')[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
        if k == 'dust':
            x0, y0, x1, y1 = s.get('box', [0, 0, W, H])
            ov = np.zeros_like(img[..., :3]); al = np.zeros(img.shape[:2], np.float32)
            for p in self.p:
                x = x0 + (p[0] * (x1 - x0) + t * 8 * (p[3] - 0.5) + 10 * math.sin(t * 0.7 + p[4] * 6)) % (x1 - x0)
                y = y0 + (p[1] * (y1 - y0) - t * 5 * p[5]) % (y1 - y0)
                r = 1 + 2.2 * p[2]; a = 0.25 + 0.5 * (0.5 + 0.5 * math.sin(t * 2 + p[4] * 9))
                cv2.circle(al, (int(x), int(y)), int(r), a, -1, cv2.LINE_AA)
            al = cv2.GaussianBlur(al, (0, 0), 1.2) * s.get('opacity', 0.6)
            img[..., :3] = img[..., :3] * (1 - al[..., None]) + col * al[..., None]
        elif k == 'shafts':
            ang = math.radians(s.get('angle', 25)); ov = np.zeros((H // 4, W // 4), np.float32)
            for i, p in enumerate(self.p[:s.get('count', 5)]):
                cx = s.get('x', W * 0.7) + (p[0] - 0.5) * s.get('spread', 500)
                w = 30 + 90 * p[1]; L = H * 1.6
                dx, dy = -math.sin(ang), math.cos(ang)
                pts = np.array([[cx - w, -50], [cx + w, -50], [cx + w + dx * L, -50 + dy * L], [cx - w + dx * L, -50 + dy * L]], np.int32)
                cv2.fillPoly(ov, [pts // 4], 0.10 + 0.08 * math.sin(t * 0.6 + p[2] * 6))
            ov = cv2.resize(cv2.GaussianBlur(ov, (0, 0), 6), (W, H)) * s.get('opacity', 0.8)
            img[..., :3] = 1 - (1 - img[..., :3]) * (1 - col * ov[..., None])   # screen
        elif k == 'leaves':
            dur = s.get('life', 6)
            for p in self.p:
                age = (t - p[2]) % dur; u = age / dur
                x = p[0] * W + u * s.get('drift', 300) + 40 * math.sin(age * 2 + p[3] * 6)
                y = -30 + u * (H + 60) * (0.6 + 0.4 * p[4])
                c = (col * (0.8 + 0.4 * p[5])).tolist()
                sz = int(4 + 5 * p[1]); a = (age * 3 + p[3] * 6)
                pts = cv2.ellipse2Poly((int(x), int(y)), (sz, max(1, int(sz * abs(math.sin(a))) )), int(math.degrees(a)), 0, 360, 30)
                cv2.fillPoly(img, [pts], c + [1.0], cv2.LINE_AA)
        elif k == 'birds':
            for p in self.p[:s.get('count', 5)]:
                age = (t + p[2]) % 8; x = (p[0] * W + age * 180 * (0.7 + p[3])) % (W + 200) - 100
                y = s.get('y', H * 0.2) + p[1] * 120 + 15 * math.sin(age * 3)
                flap = math.sin(t * 14 + p[4] * 6) * 6; sz = 6 + 5 * p[5]
                cv2.polylines(img, [np.array([[x - sz, y - flap], [x, y], [x + sz, y - flap]], np.int32)], False, (0.2, 0.18, 0.16, 1), 2, cv2.LINE_AA)
        elif k == 'haze':
            y0 = s.get('y', H * 0.4); gy = np.arange(H, dtype=np.float32)[:, None]
            al = np.clip(1 - abs(gy - y0) / s.get('height', 300), 0, 1) * s.get('opacity', 0.15) * (1 + 0.05 * math.sin(t))
            img[..., :3] = img[..., :3] * (1 - al[..., None]) + col * al[..., None]

def render(man, out, stills=False, every=None):
    W, H = man.get('size', [1920, 1080]); fps = man.get('fps', 24); dur = man['duration']
    base = os.path.dirname(os.path.abspath(man['_path']))
    cache = {}
    def img(p):
        if p not in cache: cache[p] = load_rgba(os.path.join(base, p))
        return cache[p]
    cam = man.get('camera', {}); ckeys = cam.get('keys', [[0, W / 2, H / 2, 1.0]])
    rng = np.random.default_rng(3)
    atmos = [Atmo(a, W, H, dur, rng) for a in man.get('atmo', [])]
    nframes = int(round(dur * fps))
    tmp = out + '.frames'; os.makedirs(tmp, exist_ok=True)
    pipe = None
    if not os.environ.get('B2D_STILLS'):
        pipe = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-crf', '16', out], stdin=subprocess.PIPE)
    vig = None
    counts = {}
    only = None
    if os.environ.get('B2D_STILLS'): only = {0, nframes // 2, nframes - 1}
    for f in range(nframes):
        if only is not None and f not in only: continue
        t = f / fps
        cx, cy, zoom = interp(ckeys, t)
        cx += cam.get('shake', 0) * math.sin(t * 1.3); cy += cam.get('shake', 0) * 0.6 * math.sin(t * 0.9 + 1)
        frame = np.zeros((H, W, 4), np.float32); frame[..., 3] = 1
        frame[..., :3] = np.array([int(man.get('clear', '#202020')[i:i + 2], 16) for i in (1, 3, 5)]) / 255
        vis = {k: [] for k in ('FG', 'HERO', 'MID', 'BG', 'ATMO')}
        for L in sorted(man['layers'], key=lambda l: l.get('depth', 1)):
            d = L.get('depth', 1.0)
            src = L['src']
            if 'frames' in L:   # puppet / cycle frames: {"frames": [...], "fps": 8} or blink times
                fr = L['frames']; idx = int(t * L.get('fps', 8)) % len(fr)
                if 'schedule' in L:
                    idx = 0
                    for st, si in L['schedule']:
                        if t >= st: idx = si
                if 'blinks' in L:
                    base_idx = idx if 'schedule' in L else 0
                    idx = base_idx
                    for bt in L['blinks']:
                        if bt <= t < bt + 0.12: idx = base_idx + L.get('blink_offset', 1)
                if idx >= len(fr): idx = base_idx if 'blinks' in L else idx % len(fr)
                src = fr[idx]
            a = img(src)
            pos = interp(L.get('path', []), t) if L.get('path') else np.array(L.get('pos', [0, 0]), float)
            sc = L.get('scale', 1.0)
            if L.get('bob'): pos = pos + [0, L['bob'][0] * abs(math.sin(t * math.pi * L['bob'][1]))]
            rot = L.get('sway', [0, 1])[0] * math.sin(t * 2 * math.pi / L.get('sway', [0, 1])[1]) if L.get('sway') else 0
            z = 1 + (zoom - 1) * d
            # world -> screen: parallax about camera centre
            M = cv2.getRotationMatrix2D((0, 0), rot, sc * z)
            M[:, 2] += [(pos[0] - cx * d - W / 2 * (1 - d)) * z + W / 2 * (1 - z) + 0, (pos[1] - cy * d - H / 2 * (1 - d)) * z + H / 2 * (1 - z)]
            # simpler exact form: screen = (world - cam*d - centre*(1-d)) * z + centre*(1 - z) + ... ; keep centre fixed
            M[:, 2] = [ (pos[0] - (cx - W / 2) * d - W / 2) * z + W / 2, (pos[1] - (cy - H / 2) * d - H / 2) * z + H / 2 ]
            warped = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
            if L.get('blur'): warped = cv2.GaussianBlur(warped, (0, 0), L['blur'])
            op = L.get('opacity', 1.0)
            if L.get('show'):
                s0, s1 = L['show']; fd = L.get('fade', 0.4)
                op *= float(np.clip(min((t - s0) / fd, (s1 - t) / fd), 0, 1))
                if op <= 0: continue
            al = warped[..., 3:4] * op
            frame[..., :3] = frame[..., :3] * (1 - al) + warped[..., :3] * op
            if f in (0, nframes - 1):
                cov = (warped[..., 3] > 0.5).mean()
                if cov > 0: vis[L.get('layer', 'MID')] += L.get('objects', [L['src']])
        for A in atmos: A.draw(frame, t)
        if man.get('grade'):
            g = man['grade']; frame[..., :3] = np.clip((frame[..., :3] - 0.5) * g.get('contrast', 1) + 0.5 + g.get('lift', 0), 0, 1)
        if man.get('vignette'):
            if vig is None:
                gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
                vig = (1 - man['vignette'] * ((gx / W - 0.5) ** 2 + (gy / H - 0.5) ** 2) * 2)[..., None]
            frame[..., :3] *= vig
        if f in (0, nframes - 1):
            vis['ATMO'] += [a['kind'] for a in man.get('atmo', [])]
            counts['first' if f == 0 else 'last'] = {k: len(v) for k, v in vis.items()}
        rgb = (np.clip(frame[..., :3], 0, 1) * 255).astype(np.uint8)
        if pipe is not None: pipe.stdin.write(rgb.tobytes())
        else: Image.fromarray(rgb).save(f'{tmp}/f{f:05d}.png')
    if pipe is not None:
        pipe.stdin.close(); pipe.wait()
        try: os.rmdir(tmp)
        except OSError: pass
    need = DENSITY[man.get('shot_size', 'wide')]; ok = True
    for which, c in counts.items():
        bad = [f'{k} {c[k]}<{need[k]}' for k in need if c[k] < need[k]]
        print(f"density {which}: " + ' '.join(f'{k}={c[k]}' for k in need) + ('  DENSITY FAIL: ' + ', '.join(bad) if bad else '  ok'))
        ok &= not bad
    return ok, tmp

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('shot'); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    man = json.load(open(a.shot)); man['_path'] = a.shot
    ok, tmp = render(man, a.out)
    sys.exit(0 if ok else 1)
