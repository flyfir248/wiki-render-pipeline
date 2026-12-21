"""Reference image -> Krita paint program (ops.json) for the krita2d painter.

Turns an image-model reference (character, prop or environment plate) into the same op format the Buffett
method uses, so Krita's brush engine paints the real layer: colour regions become gouache shape fills
(poly ops, sampled colours, big shapes first), strong edges become ink accent strokes, shadow regions get
pencil hatching. Transparent pixels (alpha < 0.5) are left empty, so keyed characters stay cut out.

  python img2ops.py in.png out.ops.json --w 900 --h 1200 [--colors 14] [--name hero0] [--lines 0.6] [--preview out.png]
"""
import argparse, json, os, sys
import numpy as np, cv2
from PIL import Image


def load(path):
    im = Image.open(path).convert('RGBA'); return np.asarray(im).astype(np.float32) / 255.0


def key_background(rgba, tol=0.10):
    """Plain-background renders: remove the colour connected to the image border (flood from all edges)."""
    if rgba[..., 3].min() < 0.99: return rgba
    rgb = rgba[..., :3]; h, w = rgb.shape[:2]
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    dist = np.sqrt(((rgb - bg) ** 2).sum(-1))
    cand = (dist < tol).astype(np.uint8)
    n, lab = cv2.connectedComponents(cand)
    edge_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    m = np.isin(lab, list(edge_labels)) & (cand > 0)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    a = 1.0 - cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0)
    out = rgba.copy(); out[..., 3] = np.clip(a, 0, 1); return out


def to_ops(rgba, W, H, ncol=14, lines=0.6, hatch=True, name='layer', min_area_frac=0.00012, seed=3):
    h0, w0 = rgba.shape[:2]
    sx, sy = W / w0, H / h0
    rgb = (rgba[..., :3] * 255).astype(np.uint8); alpha = rgba[..., 3]
    smooth = cv2.bilateralFilter(rgb, 9, 40, 9)
    lab = cv2.cvtColor(smooth, cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float32)
    valid = (alpha.reshape(-1) > 0.5)
    if valid.sum() < 50: return dict(W=W, H=H, name=name, objects=[], ops=[])
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
    cv2.setRNGSeed(seed)
    _, labels, centers = cv2.kmeans(lab[valid], ncol, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    full = np.full(lab.shape[0], -1, np.int32); full[valid] = labels.ravel()
    full = full.reshape(h0, w0)
    # mode filter to merge speckles
    full = cv2.medianBlur((full + 1).astype(np.uint8), 5).astype(np.int32) - 1
    regions = []
    min_area = min_area_frac * w0 * h0
    for k in range(ncol):
        m = (full == k).astype(np.uint8)
        if m.sum() < min_area: continue
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); m = cv2.dilate(m, np.ones((5, 5), np.uint8))
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        for c in cs:
            area = cv2.contourArea(c)
            if area < min_area: continue
            eps = max(1.0, 0.0025 * cv2.arcLength(c, True))
            p = cv2.approxPolyDP(c, eps, True).reshape(-1, 2)
            if len(p) < 3: continue
            mask = np.zeros((h0, w0), np.uint8); cv2.drawContours(mask, [c], -1, 1, -1)
            col = np.median(rgb[(mask > 0) & (full == k)], axis=0) if ((mask > 0) & (full == k)).any() else rgb[mask > 0].mean(0)
            L = cv2.cvtColor(np.uint8([[col]]), cv2.COLOR_RGB2LAB)[0, 0, 0]
            regions.append((area, p, col, L))
    regions.sort(key=lambda r: -r[0])   # big shapes first (back to front)
    ops, i = [], 0
    # underpainting: the whole silhouette in its median colour, so seams between shapes never show through
    am = (alpha > 0.5).astype(np.uint8)
    for c in cv2.findContours(am, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) < min_area: continue
        p = cv2.approxPolyDP(c, 1.0, True).reshape(-1, 2)
        col = np.median(rgb[am > 0], axis=0); i += 1
        ops.append(dict(op='poly', id=i, pts=[[round(float(x * sx), 1), round(float(y * sy), 1)] for x, y in p],
                        col='#%02X%02X%02X' % tuple(int(v) for v in col), alpha=1.0, grad=0.0, light=[0, -1], streak=0.0, clip=None))
    for area, p, col, L in regions:
        i += 1
        pts = [[round(float(x * sx), 1), round(float(y * sy), 1)] for x, y in p]
        ops.append(dict(op='poly', id=i, pts=pts, col='#%02X%02X%02X' % tuple(int(v) for v in col), alpha=1.0,
                        grad=0.06, light=[-0.6, -1], streak=0.04 if area > 0.02 * w0 * h0 else 0.0, clip=None))
        if hatch and L < 95 and area > 0.004 * w0 * h0:   # dark shadow masses get coloured-pencil hatching
            i += 1
            x0, y0, x1, y1 = p[:, 0].min() * sx, p[:, 1].min() * sy, p[:, 0].max() * sx, p[:, 1].max() * sy
            ops.append(dict(op='hatch', id=i, region=dict(rect=[int(x0), int(y0), int(x1), int(y1)]), col='#2A1A14', angle=58,
                            spacing=9.0, width=1.4, alpha=0.25, clip=i - 1))
    if lines > 0:
        g = cv2.cvtColor(smooth, cv2.COLOR_RGB2GRAY)
        ed = cv2.Canny(g, 110, 220)
        ed[alpha < 0.5] = 0
        cs, _ = cv2.findContours(ed, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        minlen = 0.06 * max(w0, h0)
        for c in sorted(cs, key=lambda c: -cv2.arcLength(c, False))[:60]:
            if cv2.arcLength(c, False) < minlen: break
            p = cv2.approxPolyDP(c, 1.5, False).reshape(-1, 2)
            if len(p) < 2: continue
            i += 1
            wpx = max(1.5, 2.2 * (W / 1000))
            ops.append(dict(op='stroke', id=i, pts=[[round(float(x * sx), 1), round(float(y * sy), 1)] for x, y in p],
                            col='#2A1A14', w0=wpx, w1=wpx * 0.6, alpha=lines, clip=None))
    return dict(W=W, H=H, name=name, objects=[name], ops=ops)


def preview(ops, path):
    """code-painted preview of an ops file (same look family as png mode; Krita does the real painting)"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import paint
    L = paint.Layer(ops['W'], ops['H'], ops['name'])
    for o in ops['ops']:
        if o['op'] == 'poly': L.poly(o['pts'], o['col'], smooth=False, grad=o['grad'], light=tuple(o['light']), streak=o.get('streak', 0), rough=0.8)
        elif o['op'] == 'stroke': L.stroke(o['pts'], o['col'], o['w0'], o['w1'], smooth=False, alpha=o['alpha'])
    paint.layer_png(L, path)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--w', type=int); ap.add_argument('--h', type=int); ap.add_argument('--colors', type=int, default=14)
    ap.add_argument('--name', default=None); ap.add_argument('--lines', type=float, default=0.6); ap.add_argument('--key', action='store_true')
    ap.add_argument('--preview', default=None); ap.add_argument('--no-hatch', action='store_true')
    a = ap.parse_args()
    rgba = load(a.src)
    if a.key: rgba = key_background(rgba)
    W, H = a.w or rgba.shape[1], a.h or rgba.shape[0]
    ops = to_ops(rgba, W, H, a.colors, a.lines, not a.no_hatch, a.name or os.path.basename(a.out).split('.')[0])
    json.dump(ops, open(a.out, 'w'))
    print(f'{a.out}: {len(ops["ops"])} ops')
    if a.preview: preview(ops, a.preview)
