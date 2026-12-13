"""Painterly 2D layer painter: gouache shapes, dry-brush edges, pencil hatching, paper grain."""
import numpy as np, cv2
from PIL import Image, ImageDraw

RNG = np.random.default_rng(7)

def hexc(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32) / 255.0

def smooth_noise(h, w, scale, seed=None, oct=3):
    r = np.random.default_rng(seed) if seed is not None else RNG
    out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        s = max(2, int(scale / (2 ** o)))
        small = r.random((h // s + 2, w // s + 2)).astype(np.float32)
        big = cv2.resize(small, (w + 2 * s, h + 2 * s), interpolation=cv2.INTER_CUBIC)[s:s + h, s:s + w]
        out += big * amp; tot += amp; amp *= 0.5
    return out / tot

def catmull(pts, n=12, closed=True):
    pts = np.asarray(pts, np.float32)
    if closed: P = np.vstack([pts[-1], pts, pts[0], pts[1]])
    else: P = np.vstack([pts[0], pts, pts[-1]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed: out.append(P[-2])
    return np.array(out)

class Layer:
    def __init__(self, W, H, name):
        self.W, self.H, self.name = W, H, name
        self.rgb = np.zeros((H, W, 3), np.float32); self.a = np.zeros((H, W), np.float32)
        self.count = 0   # named objects (density gate)
        self.objects = []

    def tag(self, name):
        self.count += 1; self.objects.append(name)

    # ---- masks ----
    def _mask(self, draw_fn, rough=1.5, rough_scale=18):
        ss = 2
        m = Image.new('L', (self.W * ss, self.H * ss), 0); d = ImageDraw.Draw(m)
        draw_fn(d, ss)
        m = np.asarray(m, np.float32) / 255.0
        m = cv2.resize(m, (self.W, self.H), interpolation=cv2.INTER_AREA)
        if rough > 0:
            ys, xs = np.nonzero(m > 0.01)
            if len(ys) == 0: return m
            y0, y1, x0, x1 = max(ys.min() - 20, 0), min(ys.max() + 20, self.H), max(xs.min() - 20, 0), min(xs.max() + 20, self.W)
            sub = m[y0:y1, x0:x1]; h, w = sub.shape
            nx = (smooth_noise(h, w, rough_scale, oct=2) - 0.5) * 2 * rough
            ny = (smooth_noise(h, w, rough_scale, oct=2) - 0.5) * 2 * rough
            gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
            sub = cv2.remap(sub, gx + nx, gy + ny, cv2.INTER_LINEAR, borderValue=0)
            # dry-brush bite on edge
            edge = (sub > 0.05) & (sub < 0.95)
            bite = smooth_noise(h, w, 3, oct=1)
            sub = np.where(edge, np.clip(sub * (0.6 + bite * 0.8), 0, 1), sub)
            m = np.zeros_like(m); m[y0:y1, x0:x1] = sub
        return m

    def poly(self, pts, col, smooth=True, **kw):
        P = catmull(pts) if smooth else np.asarray(pts, np.float32)
        return self.fill(lambda d, s: d.polygon([tuple(p * s) for p in P], fill=255), col, **kw)

    def ellipse(self, cx, cy, rx, ry, col, **kw):
        return self.fill(lambda d, s: d.ellipse([(cx - rx) * s, (cy - ry) * s, (cx + rx) * s, (cy + ry) * s], fill=255), col, **kw)

    def rect(self, x0, y0, x1, y1, col, **kw):
        return self.fill(lambda d, s: d.rectangle([x0 * s, y0 * s, x1 * s, y1 * s], fill=255), col, **kw)

    def fill(self, draw_fn, col, grad=0.10, mottle=0.06, rough=1.2, alpha=1.0, light=(0, -1), streak=0.0, clip=None, tag=None):
        m = self._mask(draw_fn, rough) * alpha
        if clip is not None: m = m * clip
        ys, xs = np.nonzero(m > 0.01)
        if len(ys) == 0: return m
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        h, w = y1 - y0, x1 - x0
        c = hexc(col) if isinstance(col, str) else np.asarray(col, np.float32)
        gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
        t = ((gx / max(w, 1) - 0.5) * light[0] + (gy / max(h, 1) - 0.5) * light[1])  # -0.5..0.5 toward light
        shade = 1 + grad * t * 2
        shade = shade * (1 + (smooth_noise(h, w, 40) - 0.5) * 2 * mottle)
        if streak > 0:
            sn = np.random.default_rng().random((h, w)).astype(np.float32)
            sn = cv2.GaussianBlur(sn, (0, 0), sigmaX=12, sigmaY=0.8)
            sn = (sn - sn.mean()) / (sn.std() + 1e-6)
            shade = shade * (1 + sn * streak)
        patch = np.clip(c[None, None, :] * shade[..., None], 0, 1)
        mm = m[y0:y1, x0:x1, None]
        self.rgb[y0:y1, x0:x1] = self.rgb[y0:y1, x0:x1] * (1 - mm) + patch * mm
        self.a[y0:y1, x0:x1] = self.a[y0:y1, x0:x1] * (1 - mm[..., 0]) + mm[..., 0]
        if tag: self.tag(tag)
        return m

    def stroke(self, pts, col, w0, w1=None, smooth=True, alpha=1.0, rough=0.6, closed=False, clip=None):
        P = catmull(pts, closed=closed) if (smooth and len(pts) > 2) else np.asarray(pts, np.float32)
        w1 = w0 if w1 is None else w1
        n = len(P)
        def dr(d, s):
            for i in range(n - 1):
                t = i / max(n - 2, 1)
                w = (w0 + (w1 - w0) * t) * (0.55 + 0.45 * np.sin(np.pi * min(1, t * 1.0 + 0.0)) if w1 == 0 else 1) if False else (w0 + (w1 - w0) * t)
                r = max(w * s / 2, 0.5)
                d.line([tuple(P[i] * s), tuple(P[i + 1] * s)], fill=255, width=max(1, int(2 * r)))
                d.ellipse([P[i][0] * s - r, P[i][1] * s - r, P[i][0] * s + r, P[i][1] * s + r], fill=255)
        return self.fill(dr, col, grad=0, mottle=0.08, rough=rough, alpha=alpha, clip=clip)

    def hatch(self, region_mask, col, angle=60, spacing=7, width=1.2, alpha=0.5, jitter=1.5, length=None):
        ys, xs = np.nonzero(region_mask > 0.3)
        if len(ys) == 0: return
        y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        ss = 2
        img = Image.new('L', (self.W * ss, self.H * ss), 0); d = ImageDraw.Draw(img)
        a = np.deg2rad(angle); dx, dy = np.cos(a), np.sin(a); nx, ny = -dy, dx
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = np.hypot(x1 - x0, y1 - y0) / 2 + 5
        k = -R
        while k < R:
            L = R if length is None else length
            off = RNG.uniform(-R, R) * (0 if length is None else 1)
            px, py = cx + nx * k + dx * off, cy + ny * k + dy * off
            j = RNG.normal(0, jitter, 2)
            d.line([((px - dx * L + j[0]) * ss, (py - dy * L) * ss), ((px + dx * L) * ss, (py + dy * L + j[1]) * ss)], fill=255, width=max(1, int(width * ss)))
            k += spacing * RNG.uniform(0.7, 1.3)
        m = cv2.resize(np.asarray(img, np.float32) / 255, (self.W, self.H), interpolation=cv2.INTER_AREA)
        brk = smooth_noise(self.H, self.W, 6, oct=1) > 0.35
        m = m * region_mask * brk * alpha
        c = hexc(col)
        self.rgb = self.rgb * (1 - m[..., None]) + c * m[..., None]
        self.a = np.maximum(self.a, m)

    def glow(self, cx, cy, r, col, strength=0.5):
        gy, gx = np.mgrid[0:self.H, 0:self.W].astype(np.float32)
        g = np.exp(-(((gx - cx) ** 2 + (gy - cy) ** 2) / (2 * r * r))) * strength
        edge = np.minimum(np.minimum(gx, self.W - 1 - gx), np.minimum(gy, self.H - 1 - gy))
        g = g * np.clip(edge / max(8.0, 0.6 * r), 0, 1) ** 2   # fade to zero at the layer border: no square glow boxes
        c = hexc(col)
        self.rgb = self.rgb * (1 - g[..., None]) + c * g[..., None]
        self.a = np.maximum(self.a, g)

def composite(layers, W, H, bg='#000000', grain=0.05, vignette=0.25, warm=None):
    out = np.ones((H, W, 3), np.float32) * hexc(bg)
    for L in layers:
        out = out * (1 - L.a[..., None]) + L.rgb * L.a[..., None]
    return finish(out, grain, vignette, warm)

def finish(out, grain=0.05, vignette=0.25, warm=None):
    H, W = out.shape[:2]
    g = np.random.default_rng(1).random((H, W)).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), 0.7)
    paper = smooth_noise(H, W, 6, seed=3, oct=2)
    out = out * (1 + (g[..., None] - 0.5) * grain * 2) * (1 + (paper[..., None] - 0.5) * grain)
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = ((gx / W - 0.5) ** 2 + (gy / H - 0.5) ** 2) * 2
    out = out * (1 - vignette * v[..., None])
    if warm is not None:
        out = out * 0.92 + hexc(warm) * 0.08 * out.mean(axis=2, keepdims=True) * 2
    return np.clip(out, 0, 1)

def save(arr, path):
    Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).save(path)

def layer_png(L, path):
    rgba = np.dstack([L.rgb, L.a]); Image.fromarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8), 'RGBA').save(path)
