"""Shot runner: a shot is built from layer specs; run in 'png' mode (code-painted preview) or 'ops' mode (Krita paint programs)."""
import os, json, sys
import numpy as np
import paint, record

MODE = os.environ.get('B2D_MODE', 'png')   # png | ops
OUT = os.environ.get('B2D_OUT', 'D:/BlenderWorkspace/01_PROJECTS/buffett_power_of_waiting/b2d/shots')

class Dual:
    """Hybrid mode: paints the cloud preview PNG and records the Krita paint program at the same time."""
    def __init__(self, W, H, name): self.p = paint.Layer(W, H, name); self.r = record.RecLayer(W, H, name)
    def __getattr__(self, k):
        a = getattr(self.p, k)
        if not callable(a): return a
        b = getattr(self.r, k, None)
        def f(*x, **y):
            out = a(*x, **y)
            if b is not None: b(*x, **y)
            return out
        return f

def new_layer(W, H, name, krita=False):
    """png: cloud paint.  ops: Krita program.  hybrid: environment layers are cloud plates (PNG only);
    layers made with krita=True (characters) get the cloud PNG as a fallback plus a Krita program."""
    if MODE == 'ops': return record.RecLayer(W, H, name)
    if MODE == 'hybrid' and krita: return Dual(W, H, name)
    return paint.Layer(W, H, name)

def _save_layer(L, path_noext):
    if isinstance(L, Dual): paint.layer_png(L.p, path_noext + '.png'); L.r.save(path_noext + '.ops.json')
    elif isinstance(L, record.RecLayer): L.save(path_noext + '.ops.json')
    else: paint.layer_png(L, path_noext + '.png')

def cam(kind, dur, amt=1.0, cx=960, cy=540):
    if kind == 'push': return [[0, cx, cy, 1.0], [dur, cx, cy, 1.0 + 0.06 * amt]]
    if kind == 'pull': return [[0, cx, cy, 1.0 + 0.06 * amt], [dur, cx, cy, 1.0]]
    if kind == 'track': return [[0, cx, cy, 1.0], [dur, cx + 300 * amt, cy, 1.0]]
    if kind == 'crane_down': return [[0, cx, cy - 140 * amt, 1.0], [dur, cx, cy, 1.0]]
    if kind == 'crane_up': return [[0, cx, cy, 1.0], [dur, cx, cy - 140 * amt, 1.0]]
    if kind == 'pan': return [[0, cx - 120 * amt, cy, 1.0], [dur, cx + 120 * amt, cy, 1.0]]
    if kind == 'drift': return [[0, cx, cy, 1.0], [dur, cx + 20, cy - 8, 1.02]]
    return [[0, cx, cy, 1.0], [dur, cx, cy, 1.0]]

class Shot:
    def __init__(self, sid, dur, size, camera, title=''):
        self.sid, self.dur, self.size, self.title = sid, dur, size, title
        self.camera = camera; self.layers = []; self.atmo = []; self.grade = {'contrast': 1.03}; self.vignette = 0.25
        self.dir = os.path.join(OUT, sid); os.makedirs(self.dir, exist_ok=True)
    def layer(self, name, L, kind, depth, pos=(0, 0), objects=None, **extra):
        """Save the painted layer and register it. extra: scale, path, bob, sway, blur, frames, blinks, schedule, opacity."""
        _save_layer(L, os.path.join(self.dir, name))
        spec = dict(src=name + '.png', layer=kind, depth=depth, pos=list(pos), objects=objects or L.objects or [name])
        spec.update(extra); self.layers.append(spec)
    def frames(self, names, Ls, kind, depth, pos=(0, 0), objects=None, **extra):
        for n, L in zip(names, Ls):
            _save_layer(L, os.path.join(self.dir, n))
        spec = dict(src=names[0] + '.png', frames=[n + '.png' for n in names], layer=kind, depth=depth, pos=list(pos), objects=objects or [names[0]])
        spec.update(extra); self.layers.append(spec)
    def save(self):
        m = dict(name=f'{self.sid} {self.title}', size=[1920, 1080], fps=24, duration=self.dur, shot_size=self.size,
                 camera=dict(keys=self.camera), layers=self.layers, atmo=self.atmo, grade=self.grade, vignette=self.vignette)
        json.dump(m, open(os.path.join(self.dir, 'shot.json'), 'w'), indent=1)
        return m
