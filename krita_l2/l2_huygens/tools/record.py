"""RecLayer: same drawing API as paint.Layer, but records vector ops to JSON for the Krita painter.
Ops: poly (smoothed points), ellipse, rect, stroke (points, w0, w1), hatch (polygon region approximated by bbox + clip ref),
glow (soft radial light). poly/ellipse carry mottle: strength of the soft in-shape value noise the cloud preview applies
(paint.py: shade *= 1 + (noise - 0.5) * 2 * mottle, noise scale ~40 px; default 0.06)."""
import json, numpy as np
from paint import catmull

class RecLayer:
    def __init__(self, W, H, name):
        self.W, self.H, self.name = W, H, name; self.ops = []; self.count = 0; self.objects = []
        self._id = 0
    def tag(self, name): self.count += 1; self.objects.append(name)
    def _push(self, op):
        self._id += 1; op['id'] = self._id; self.ops.append(op); return self._id
    def poly(self, pts, col, smooth=True, grad=0.1, alpha=1.0, clip=None, tag=None, streak=0.0, light=(0, -1), mottle=0.06, **kw):
        P = catmull(pts) if smooth else np.asarray(pts, np.float32)
        if tag: self.tag(tag)
        return self._push(dict(op='poly', pts=np.round(P, 1).tolist(), col=col, alpha=alpha, grad=grad, light=list(light), streak=streak, clip=clip, mottle=mottle))
    def ellipse(self, cx, cy, rx, ry, col, alpha=1.0, grad=0.1, clip=None, tag=None, light=(0, -1), mottle=0.06, **kw):
        if tag: self.tag(tag)
        return self._push(dict(op='ellipse', c=[cx, cy], r=[rx, ry], col=col, alpha=alpha, grad=grad, light=list(light), clip=clip, mottle=mottle))
    def rect(self, x0, y0, x1, y1, col, alpha=1.0, grad=0.1, clip=None, tag=None, light=(0, -1), streak=0.0, mottle=0.06, **kw):
        if tag: self.tag(tag)
        return self._push(dict(op='poly', pts=[[x0, y0], [x1, y0], [x1, y1], [x0, y1]], col=col, alpha=alpha, grad=grad, light=list(light), streak=streak, clip=clip, mottle=mottle))
    def fill(self, *a, **k): return None
    def stroke(self, pts, col, w0, w1=None, smooth=True, alpha=1.0, clip=None, **kw):
        P = catmull(pts, closed=False) if (smooth and len(pts) > 2) else np.asarray(pts, np.float32)
        return self._push(dict(op='stroke', pts=np.round(P, 1).tolist(), col=col, w0=float(w0), w1=float(w0 if w1 is None else w1), alpha=alpha, clip=clip))
    def hatch(self, region, col, angle=60, spacing=7, width=1.2, alpha=0.5, **kw):
        if isinstance(region, np.ndarray):
            ys, xs = np.nonzero(region > 0.3)
            if len(ys) == 0: return None
            region = dict(rect=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())])
        return self._push(dict(op='hatch', region=region, col=col, angle=angle, spacing=float(spacing), width=float(width), alpha=alpha))
    def glow(self, cx, cy, r, col, strength=0.5, **k):   # soft radial light (airbrush): Gaussian falloff, sigma = r
        return self._push(dict(op='glow', c=[float(cx), float(cy)], r=float(r), col=col, strength=float(strength)))
    def save(self, path): json.dump(dict(W=self.W, H=self.H, name=self.name, objects=self.objects, ops=self.ops), open(path, 'w'), default=lambda o: o.item() if hasattr(o, 'item') else o.tolist())
