"""Pitch drop (3 Jan) environment library, Level-2. A 1927 Brisbane physics lab (timber panelling, sash windows onto
jacaranda and sandstone arches, glass-fronted cabinets, brass instruments, chalkboard), the funnel in its bell jar,
pitch in every state (steaming pot, glossy slab, shards, slow drops), and the modern display cabinet, corridor,
webcam and live stream. Palette: warm teak and brass, jacaranda violet, sandstone, glossy black pitch with cool
blue glints, bell-jar glass in pale cyan."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
TEAK, TEAK_D, BRASS, SAND, JAC = '#8A5A34', '#5A3A22', '#C8A040', '#E0C08A', '#9A7AD0'
PITCH, PITCH_HI, GLASS = '#16120F', '#5A6A7A', '#CFE4EE'


def window_view(L, x0, y0, x1, y1, rng, mode='day'):
    """Sash window: sky, sandstone arches of the Great Court-style cloister, a flowering jacaranda."""
    sky = ('#8AC0E8', '#E8F2F8') if mode == 'day' else ('#1A2440', '#3A4A6A')
    for k in range(12): L.rect(x0, y0 + (y1 - y0) * k / 12, x1, y0 + (y1 - y0) * (k + 1) / 12 + 2, mix(sky[0], sky[1], k / 11), rough=0, grad=0.0)
    ay = y0 + (y1 - y0) * 0.55; L.rect(x0, ay, x1, y1, SAND if mode == 'day' else '#6A6070', grad=0.3, light=LT, rough=0)
    for k in range(4):
        ax = x0 + (x1 - x0) * (0.12 + k * 0.25); r_ = (x1 - x0) * 0.05
        oc = '#5A463C' if mode == 'day' else '#1A1A2A'; L.rect(ax - r_, ay + r_ * 0.9, ax + r_, y1 - (y1 - ay) * 0.3, oc, rough=0); L.poly(ell_pts(ax, ay + r_ * 0.9, r_, r_ * 0.9, 0, 16), oc); L.stroke([(ax - r_ * 1.15, ay + r_ * 0.9)] + [(ax + np.cos(a) * r_ * 1.15, ay + r_ * 0.9 + np.sin(a) * r_ * 1.05) for a in np.linspace(np.pi, 2 * np.pi, 12)], light(SAND, 0.3), 3, alpha=0.8)
    L.rect(x0, y1 - (y1 - ay) * 0.3, x1, y1, '#6A9A4A' if mode == 'day' else '#2A3A2A', grad=0.3, light=LT, rough=0); L.stroke([(x0, ay + 4), (x1, ay + 4)], light(SAND, 0.3), 4); L.poly([(x0, ay), (x0 + (x1 - x0) * 0.2, ay - (y1 - y0) * 0.06), (x0 + (x1 - x0) * 0.4, ay)], '#B8744A' if mode == 'day' else '#3A2A2A')
    L.tag('sandstone cloister arches'); L.tag('lawn of the Great Court')
    if mode == 'day':
        jx = x0 + (x1 - x0) * 0.7; L.stroke([(jx, y1), (jx - 10, ay - 20), (jx + 30, y0 + (y1 - y0) * 0.3)], '#4A3A2E', (x1 - x0) * 0.03, (x1 - x0) * 0.012)
        cx_, cy_, rw = jx, y0 + (y1 - y0) * 0.28, (x1 - x0) * 0.4
        for _ in range(110):
            a = rng.uniform(0, 2 * np.pi); d = rng.uniform(0, 1) ** 0.6; px, py = cx_ + np.cos(a) * d * rw, cy_ + np.sin(a) * d * rw * 0.55
            L.poly(ell_pts(px, py, rw * rng.uniform(0.04, 0.08), rw * rng.uniform(0.03, 0.05), 0, 8, 0.3, rng), shade(JAC, 0.3) if py > cy_ + rw * 0.2 else rng.choice([JAC, light(JAC, 0.25), light(JAC, 0.4)]), alpha=0.92)
        L.tag('flowering jacaranda')
    L.rect(x0, y0, x1, y1, '#FFFFFF', rough=0, alpha=0.08)
    fw = max(8, (x1 - x0) * 0.05)
    for xx in (x0, x1): L.rect(xx - fw / 2, y0 - fw / 2, xx + fw / 2, y1 + fw / 2, '#F0EAD8', grad=0.3, light=LT, rough=0)
    for yy in (y0, (y0 + y1) / 2, y1): L.rect(x0 - fw / 2, yy - fw / 2, x1 + fw / 2, yy + fw / 2, '#F0EAD8', grad=0.3, light=LT, rough=0)
    L.stroke([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], '#F0EAD8', fw * 0.5)
    L.tag('sash window')


def panelling(L, x0, x1, y0, y1, rng, col=TEAK):
    L.rect(x0, y0, x1, y1, col, grad=0.35, light=LT, rough=0, mottle=0.12)
    n = max(2, int((x1 - x0) / 220))
    for k in range(n):
        a = x0 + (x1 - x0) * k / n + 20; b = x0 + (x1 - x0) * (k + 1) / n - 20
        L.rect(a, y0 + 30, b, y1 - 30, shade(col, 0.15), rough=0, grad=0.3, light=LT); L.stroke([(a, y0 + 30), (b, y0 + 30)], light(col, 0.35), 3); L.stroke([(a, y1 - 30), (b, y1 - 30)], shade(col, 0.4), 3)
        for _ in range(4): yy = rng.uniform(y0 + 40, y1 - 40); L.stroke([(a + 6, yy), ((a + b) / 2, yy + rng.uniform(-6, 6)), (b - 6, yy)], shade(col, 0.25), 1.5, alpha=0.5)
    L.stroke([(x0, y0), (x1, y0)], light(col, 0.3), 8); L.tag('teak panelling')


def lab_room(L, W, H, rng, mode='day', floor=0.78):
    """1927 lab: plaster upper walls, teak dado, two sash windows, chalkboard, glass cabinet with glassware, gas pendant
    lamps, wall clock, framed periodic table, parquet floor."""
    fy = H * floor
    L.rect(0, 0, W, fy, '#EADFC4' if mode == 'day' else '#5A5048', grad=0.3, light=LT, rough=0, mottle=0.035); L.tag('plaster walls')
    for k in range(10): L.stroke([(0, H * 0.06 + k * 4), (W, H * 0.06 + k * 4)], '#D8C8A8', 2, alpha=0.6) if k % 3 == 0 else None
    L.tag('cornice')
    window_view(L, W * 0.06, H * 0.12, W * 0.3, H * 0.44, rng, mode); window_view(L, W * 0.7, H * 0.12, W * 0.94, H * 0.44, rng, mode)
    for wx in (W * 0.18, W * 0.82):
        L.poly([(wx - W * 0.12, H * 0.44), (wx + W * 0.12, H * 0.44), (wx + W * 0.2, fy), (wx - W * 0.04, fy)], '#FFF6D8', alpha=0.12 if mode == 'day' else 0.0)
    L.tag('window light on the floor')
    cx0, cx1 = W * 0.36, W * 0.64; L.rect(cx0, H * 0.14, cx1, H * 0.4, '#2E3E36', grad=0.3, light=LT, rough=0, mottle=0.15); L.rect(cx0 - 10, H * 0.14 - 10, cx1 + 10, H * 0.14, TEAK, rough=0); L.rect(cx0 - 10, H * 0.4, cx1 + 10, H * 0.4 + 14, TEAK, rough=0)
    for k in range(7): yy = H * 0.17 + k * H * 0.03; L.stroke([(cx0 + 30, yy), (cx0 + 30 + rng.uniform(80, (cx1 - cx0) * 0.8), yy + rng.uniform(-3, 3))], '#E8ECE4', 3, alpha=0.75)
    L.stroke([(cx0 + (cx1 - cx0) * 0.6, H * 0.3), (cx0 + (cx1 - cx0) * 0.75, H * 0.22), (cx0 + (cx1 - cx0) * 0.88, H * 0.36)], '#E8ECE4', 3, alpha=0.8)   # curve sketch
    L.tag('chalkboard with viscosity sums'); [L.rect(cx0 + 20 + k * 30, H * 0.4 + 2, cx0 + 40 + k * 30, H * 0.4 + 10, '#F4F2EC', rough=0) for k in range(3)]; L.tag('chalk on the ledge')
    panelling(L, 0, W, fy - H * 0.2, fy, rng)
    gx = W * 0.5; L.rect(gx - 40, H * 0.03, gx + 40, H * 0.05, BRASS, rough=0); L.stroke([(gx, 0), (gx, H * 0.03)], BRASS, 4)
    for d in (-1, 1): L.stroke([(gx, H * 0.05), (gx + d * 90, H * 0.08)], BRASS, 4); L.poly(ell_pts(gx + d * 90, H * 0.095, 22, 30, 0, 12), '#FFF2C0'); L.glow(gx + d * 90, H * 0.095, 140, '#FFE8A0', 0.35 if mode == 'day' else 0.7)
    L.tag('brass gas pendant')
    clx, cly = W * 0.66, H * 0.08; L.poly(ell_pts(clx, cly, 46, 46, 0, 24), TEAK_D, grad=0.4, light=LT); L.poly(ell_pts(clx, cly, 38, 38, 0, 24), '#F4F0E4'); L.stroke([(clx, cly), (clx, cly - 28)], '#1A1A1A', 3); L.stroke([(clx, cly), (clx + 20, cly + 6)], '#1A1A1A', 3)
    for k in range(12): a = k * np.pi / 6; L.ellipse(clx + np.cos(a) * 32, cly + np.sin(a) * 32, 2, 2, '#1A1A1A')
    L.tag('wall clock')
    L.rect(W * 0.32, H * 0.45, W * 0.44, H * 0.53, '#F4ECD8', rough=0); [L.rect(W * 0.32 + 8 + (k % 9) * W * 0.012, H * 0.46 + (k // 9) * H * 0.012, W * 0.32 + 8 + (k % 9) * W * 0.012 + W * 0.01, H * 0.46 + (k // 9) * H * 0.012 + H * 0.01, rng.choice(['#E8C8A0', '#C8D8E8', '#D8E8C8']), rough=0) for k in range(45)]; L.rect(W * 0.32 - 8, H * 0.45 - 8, W * 0.44 + 8, H * 0.53 + 8, TEAK_D, rough=0, alpha=0.0)
    L.tag('periodic table chart')
    L.rect(0, fy, W, H, '#7A5232', grad=0.35, light=LT, rough=0, mottle=0.12)
    for k in range(int(W / 60) + 2):
        for j in range(int((H - fy) / 40) + 1): L.stroke([(k * 60 + (j % 2) * 30, fy + j * 40), (k * 60 + (j % 2) * 30 + 56, fy + j * 40)], '#5A3A22', 2, alpha=0.5)
    L.tag('parquet floor')


def glass_cabinet(L, x, base, w, h, rng, modern=False, shelves=True):
    col = TEAK if not modern else '#C8CCD4'
    L.rect(x - w / 2, base - h, x + w / 2, base, col, grad=0.35, light=LT, rough=0)
    L.rect(x - w / 2 + 14, base - h + 14, x + w / 2 - 14, base - h * 0.3, '#DCEAF0', rough=0, alpha=0.7)
    for k in range(3 if shelves else 0):
        sy = base - h + 14 + (h * 0.7 - 14) * (k + 1) / 3.2; L.rect(x - w / 2 + 14, sy, x + w / 2 - 14, sy + 6, shade(col, 0.2), rough=0)
        for j in range(int(w / 60)):
            gx = x - w / 2 + 40 + j * 56
            if (j + k) % 3 == 0: L.poly([(gx - 12, sy), (gx + 12, sy), (gx + 6, sy - 40), (gx - 6, sy - 40)], GLASS, alpha=0.75); L.rect(gx - 4, sy - 54, gx + 4, sy - 40, GLASS, rough=0, alpha=0.75)
            elif (j + k) % 3 == 1: L.poly(ell_pts(gx, sy - 18, 16, 18, 0, 12), GLASS, alpha=0.75); L.rect(gx - 4, sy - 46, gx + 4, sy - 30, GLASS, rough=0, alpha=0.75); L.poly(ell_pts(gx, sy - 12, 12, 8, 0, 10), rng.choice(['#C84A4A', '#4A8AC8', '#E8C040']), alpha=0.7)
            else: L.rect(gx - 10, sy - 50, gx + 10, sy, GLASS, rough=0, alpha=0.75)
    L.stroke([(x - w / 2 + 30, base - h + 30), (x - w / 2 + 60, base - h * 0.4)], '#FFFFFF', 5, alpha=0.5)
    L.rect(x - w / 2 + 14, base - h * 0.28, x + w / 2 - 14, base - 14, shade(col, 0.12), grad=0.3, light=LT, rough=0); [L.ellipse(x + d * w * 0.2, base - h * 0.15, 5, 5, BRASS) for d in (-1, 1)]
    L.tag('glass-fronted cabinet' if not modern else 'display case'); L.tag('glassware')


def bench(L, x0, x1, top, H, rng, col=TEAK):
    L.rect(x0, top, x1, top + 28, light(col, 0.05), grad=0.3, light=LT, rough=0); L.stroke([(x0, top + 2), (x1, top + 2)], light(col, 0.4), 4)
    L.rect(x0 + 20, top + 28, x1 - 20, H, shade(col, 0.15), grad=0.35, light=LT, rough=0)
    n = max(1, int((x1 - x0) / 200))
    for k in range(n): a = x0 + 30 + k * (x1 - x0 - 60) / n; L.rect(a + 10, top + 50, a + (x1 - x0 - 60) / n - 10, top + 140, shade(col, 0.05), rough=0); L.ellipse(a + (x1 - x0 - 60) / n / 2, top + 95, 7, 7, BRASS)
    L.tag('teak lab bench')


def retort_funnel(L, x, base, h, rng, fill=0.85, cut=False, drop=0.0, steam=False, liquid=PITCH):
    """Iron retort stand with a ring clamp holding a glass funnel full of pitch; optionally sealed (cut=False) and a
    hanging drop of length drop (0..1)."""
    L.rect(x - h * 0.25, base - h * 0.04, x + h * 0.15, base, '#2A2A2E', grad=0.3, light=LT, rough=0); L.stroke([(x - h * 0.18, base), (x - h * 0.18, base - h)], '#3A3A40', h * 0.025)
    fy = base - h * 0.72; fw = h * 0.22
    L.stroke([(x - h * 0.18, fy), (x - fw, fy)], '#3A3A40', h * 0.02); L.poly(ell_pts(x, fy, fw * 1.05, fw * 0.2, 0, 18), '#3A3A40', alpha=0.9)
    cone = [(x - fw, fy), (x + fw, fy), (x + fw * 0.12, fy + fw * 1.2), (x - fw * 0.12, fy + fw * 1.2)]
    L.poly(cone, GLASS, alpha=0.55, smooth=False)
    pt = fy + (fw * 1.2) * (1 - fill); pw = fw * (1 - (pt - fy) / (fw * 1.2)) + fw * 0.12 * ((pt - fy) / (fw * 1.2))
    L.poly([(x - pw, pt), (x + pw, pt), (x + fw * 0.12, fy + fw * 1.2), (x - fw * 0.12, fy + fw * 1.2)], liquid, grad=0.4, light=LT, smooth=False, alpha=1.0 if liquid == PITCH else 0.75)
    L.poly(ell_pts(x, pt, pw, fw * 0.12, 0, 16), '#2A2622' if liquid == PITCH else light(liquid, 0.3)); L.stroke([(x - pw * 0.6, pt + 4), (x - fw * 0.2, fy + fw * 0.9)], PITCH_HI, 3, alpha=0.6)
    stem_b = fy + fw * 1.2 + h * 0.16
    L.rect(x - fw * 0.1, fy + fw * 1.2, x + fw * 0.1, stem_b, GLASS, rough=0, alpha=0.6)
    if not cut: L.poly(ell_pts(x, stem_b, fw * 0.12, fw * 0.08, 0, 10), '#8A7A6A'); L.tag('sealed funnel stem')
    else: L.rect(x - fw * 0.08, fy + fw * 1.2, x + fw * 0.08, stem_b, liquid, rough=0)
    L.stroke([(x + fw * 0.6, fy + 4), (x + fw * 0.15, fy + fw * 1.1)], '#FFFFFF', 3, alpha=0.6)
    if drop > 0: pitch_drop(L, x, stem_b, fw * 0.32, drop)
    L.tag('glass funnel of pitch'); L.tag('retort stand')
    return stem_b


def pitch_drop(L, x, top, r, t, fallen=False):
    """A drop of pitch: neck stretching thinner as t goes 0..1, glossy bulb with cool rim light and a warm spec."""
    if fallen: return
    ln = r * (0.6 + 3.2 * t); bulb_r = r * (0.7 + 0.5 * t); neck = r * (0.6 - 0.45 * t)
    by = top + ln
    L.poly([(x - neck, top), (x + neck, top), (x + bulb_r * 0.7, by - bulb_r * 0.6), (x - bulb_r * 0.7, by - bulb_r * 0.6)], PITCH, smooth=True)
    L.poly(ell_pts(x, by, bulb_r, bulb_r * 1.1, 0, 18), PITCH, grad=0.3, light=LT)
    L.stroke([(x - bulb_r * 0.6, by - bulb_r * 0.2), (x - bulb_r * 0.3, by + bulb_r * 0.7)], PITCH_HI, max(2, bulb_r * 0.12), alpha=0.7)
    L.ellipse(x + bulb_r * 0.3, by - bulb_r * 0.4, bulb_r * 0.16, bulb_r * 0.1, '#F4F0E8', alpha=0.85)
    L.tag('a drop of pitch')


def beaker(L, x, base, w, h, drops=0, rng=None, water=0.0):
    L.poly([(x - w / 2, base - h), (x + w / 2, base - h), (x + w / 2, base), (x - w / 2, base)], GLASS, alpha=0.45, smooth=False)
    if water: L.rect(x - w / 2 + 3, base - h * water, x + w / 2 - 3, base - 3, '#7AB8E0', rough=0, alpha=0.6); L.tag('water')
    for k in range(drops): L.poly(ell_pts(x - w * 0.3 + (k % 4) * w * 0.2, base - 10 - (k // 4) * 14, w * 0.1, w * 0.06, 0, 10), PITCH, grad=0.4, light=LT); L.ellipse(x - w * 0.3 + (k % 4) * w * 0.2 + 3, base - 13 - (k // 4) * 14, 3, 2, PITCH_HI)
    for k in range(5): L.stroke([(x - w / 2 + 3, base - h * (0.2 + k * 0.15)), (x - w / 2 + 14, base - h * (0.2 + k * 0.15))], '#FFFFFF', 2, alpha=0.6)
    L.stroke([(x + w * 0.3, base - h + 6), (x + w * 0.3, base - 6)], '#FFFFFF', 4, alpha=0.5); outline(L, [(x - w / 2, base - h), (x - w / 2, base), (x + w / 2, base), (x + w / 2, base - h)], 2, '#8AA0AA', 0.6, closed=False)
    L.tag('glass beaker' + (' with fallen drops' if drops else ''))


def bell_jar(L, x, base, h, rng, drop=0.5, drops=0, glow=False):
    """The display: timber base, bell jar dome, funnel on a stand inside, beaker underneath with the fallen drops."""
    w = h * 0.36
    L.rect(x - w * 1.2, base - h * 0.08, x + w * 1.2, base, TEAK, grad=0.35, light=LT, rough=0); L.stroke([(x - w * 1.2, base - h * 0.08), (x + w * 1.2, base - h * 0.08)], light(TEAK, 0.4), 3)
    b0 = base - h * 0.08; beaker(L, x, b0, w * 0.7, h * 0.28, drops)
    L.stroke([(x - w * 0.7, b0), (x - w * 0.7, b0 - h * 0.62)], '#3A3A40', 4); L.stroke([(x + w * 0.7, b0), (x + w * 0.7, b0 - h * 0.62)], '#3A3A40', 4); L.stroke([(x - w * 0.7, b0 - h * 0.62), (x + w * 0.7, b0 - h * 0.62)], '#3A3A40', 5)
    fy = b0 - h * 0.62; fw = w * 0.6
    L.poly([(x - fw, fy - fw * 0.5), (x + fw, fy - fw * 0.5), (x + fw * 0.12, fy + fw * 0.5), (x - fw * 0.12, fy + fw * 0.5)], PITCH, grad=0.4, light=LT, smooth=False)
    L.stroke([(x - fw, fy - fw * 0.5), (x - fw * 0.12, fy + fw * 0.5)], GLASS, 3, alpha=0.6); L.stroke([(x - fw * 0.7, fy - fw * 0.4), (x - fw * 0.1, fy + fw * 0.4)], PITCH_HI, 3, alpha=0.6)
    L.rect(x - fw * 0.1, fy + fw * 0.5, x + fw * 0.1, fy + fw * 0.8, PITCH, rough=0)
    if drop > 0: pitch_drop(L, x, fy + fw * 0.8, fw * 0.2, drop)
    dome = [(x - w, b0)] + [(x + np.cos(a) * w, b0 - h * 0.7 + np.sin(a) * w * 0.9) for a in np.linspace(np.pi, 2 * np.pi, 20)] + [(x + w, b0)]
    L.poly(dome, '#DCEEF4', alpha=0.1); L.stroke(dome, '#F4FCFF', 5, alpha=0.85); L.stroke(dome, '#8AA8B4', 2, alpha=0.6); L.poly(ell_pts(x, b0 - h * 0.7 - w * 0.9, w * 0.12, w * 0.06, 0, 10), '#DCEEF4', alpha=0.6)
    L.stroke([(x - w * 0.8, b0 - h * 0.1), (x - w * 0.85, b0 - h * 0.6), (x - w * 0.5, b0 - h * 0.85)], '#FFFFFF', 6, 2, alpha=0.55)
    if glow: L.glow(x, fy + fw, h * 0.35, '#9AD0E8', 0.15)
    L.tag('the pitch drop in its bell jar')


def pitch_pot(L, x, base, s, rng, steam=True):
    L.poly([(x - s * 0.5, base - s * 0.7), (x + s * 0.5, base - s * 0.7), (x + s * 0.44, base), (x - s * 0.44, base)], '#3A3A40', grad=0.45, light=LT, smooth=False)
    L.poly(ell_pts(x, base - s * 0.7, s * 0.5, s * 0.1, 0, 16), PITCH); L.poly(ell_pts(x - s * 0.1, base - s * 0.72, s * 0.2, s * 0.04, 0, 12), PITCH_HI, alpha=0.6)
    L.stroke([(x + s * 0.5, base - s * 0.55), (x + s * 1.0, base - s * 0.65)], '#2A2A2E', s * 0.08)
    if steam:
        for k in range(4): x0 = x - s * 0.3 + k * s * 0.2; L.stroke([(x0, base - s * 0.8), (x0 + s * 0.1, base - s * 1.1), (x0 - s * 0.05, base - s * 1.4), (x0 + s * 0.08, base - s * 1.7)], '#F4F4F0', s * 0.06, s * 0.02, alpha=0.45)
        L.tag('steam')
    L.tag('pot of hot pitch')


def bunsen(L, x, base, s, lit=True):
    L.poly(ell_pts(x, base - s * 0.05, s * 0.3, s * 0.07, 0, 12), '#3A3A40', grad=0.3, light=LT); L.rect(x - s * 0.06, base - s * 0.8, x + s * 0.06, base - s * 0.05, BRASS, grad=0.4, light=LT, rough=0)
    L.stroke([(x - s * 0.06, base - s * 0.2), (x - s * 0.6, base - s * 0.1)], '#C84A2A', s * 0.06)
    if lit: L.poly([(x - s * 0.08, base - s * 0.8), (x, base - s * 1.3), (x + s * 0.08, base - s * 0.8)], '#6AA8F0', alpha=0.8); L.poly([(x - s * 0.04, base - s * 0.8), (x, base - s * 1.05), (x + s * 0.04, base - s * 0.8)], '#E8F4FF'); L.glow(x, base - s * 0.95, s * 0.6, '#8AC0F0', 0.4)
    L.tag('bunsen burner')


def pitch_slab(L, x, y, s, rng, broken=0.0):
    """Glossy slab of pitch on a cloth; broken 0..1 opens a star of cracks and throws shards."""
    L.poly(ell_pts(x, y + s * 0.2, s * 1.1, s * 0.3, 0, 16), '#E8E2D4', grad=0.3, light=LT)
    slab = [(x - s * 0.8, y), (x - s * 0.5, y - s * 0.3), (x + s * 0.6, y - s * 0.32), (x + s * 0.85, y - s * 0.05), (x + s * 0.6, y + s * 0.15), (x - s * 0.6, y + s * 0.16)]
    L.poly(slab, PITCH, grad=0.35, light=LT); L.stroke([(x - s * 0.5, y - s * 0.26), (x + s * 0.5, y - s * 0.28)], PITCH_HI, 4, alpha=0.7); L.ellipse(x + s * 0.3, y - s * 0.2, s * 0.12, s * 0.03, '#F4F0E8', alpha=0.7)
    if broken > 0:
        for k in range(7): a = k * 0.9 + 0.3; L.stroke([(x, y - s * 0.08), (x + np.cos(a) * s * 0.7 * broken, y - s * 0.08 + np.sin(a) * s * 0.2 * broken)], PITCH_HI, 2.5, alpha=0.9)
        r = np.random.default_rng(3)
        for _ in range(int(14 * broken)):
            a = r.uniform(-np.pi, 0); d = r.uniform(0.5, 1.6) * s * broken; px, py = x + np.cos(a) * d, y - s * 0.1 + np.sin(a) * d * 0.7; z = r.uniform(0.05, 0.12) * s
            L.poly([(px - z, py), (px, py - z * 1.3), (px + z * 0.8, py + z * 0.2)], PITCH, grad=0.4, light=LT, smooth=False); L.stroke([(px - z * 0.6, py - z * 0.1), (px, py - z * 1.1)], PITCH_HI, 2, alpha=0.8)
        L.tag('shattered pitch shards')
    L.tag('slab of pitch')


def hammer(L, x, y, s, ang=-0.6):
    c, sn = np.cos(ang), np.sin(ang); R = lambda a, b: (x + a * c - b * sn, y + a * sn + b * c)
    L.stroke([R(0, 0), R(s, 0)], '#A87A4A', s * 0.08, s * 0.07); L.poly([R(s * 0.9, -s * 0.22), R(s * 1.08, -s * 0.22), R(s * 1.08, s * 0.22), R(s * 0.9, s * 0.22)], '#5A5E64', grad=0.4, light=LT, smooth=False)
    L.tag('hammer')


def calendar_years(L, x, y, s, year, rng):
    L.rect(x - s * 0.5, y - s * 0.6, x + s * 0.5, y + s * 0.6, '#F4F0E4', grad=0.25, light=LT, rough=0); L.rect(x - s * 0.5, y - s * 0.6, x + s * 0.5, y - s * 0.3, '#B83A2A', rough=0)
    for k in range(3): L.ellipse(x - s * 0.3 + k * s * 0.3, y - s * 0.6, s * 0.04, s * 0.04, '#3A3A40')
    for j in range(4):
        for i in range(7): L.rect(x - s * 0.42 + i * s * 0.12, y - s * 0.2 + j * s * 0.18, x - s * 0.34 + i * s * 0.12, y - s * 0.1 + j * s * 0.18, '#D8D0C0', rough=0)
    L.tag(f'wall calendar {year}')


def corridor(L, W, H, rng, night=False):
    """Modern university corridor: pale walls, notice board, framed photos, terrazzo floor, fluorescent strips."""
    L.rect(0, 0, W, H * 0.8, '#E8E6E0' if not night else '#3A3E4A', grad=0.3, light=LT, rough=0, mottle=0.06); L.tag('corridor walls')
    for k in range(3): L.rect(W * (0.1 + k * 0.32), H * 0.04, W * (0.26 + k * 0.32), H * 0.055, '#FFFFFF' if not night else '#8A9AB0', rough=0); L.glow(W * (0.18 + k * 0.32), H * 0.05, 200, '#F4F8FF', 0.3 if not night else 0.15)
    L.tag('fluorescent lights')
    L.rect(W * 0.04, H * 0.24, W * 0.3, H * 0.42, '#B8865A', rough=0, mottle=0.2)
    for _ in range(9): px, py = rng.uniform(W * 0.06, W * 0.26), rng.uniform(H * 0.26, H * 0.38); L.rect(px, py, px + 60, py + 46, rng.choice(['#F4F2EC', '#F8E888', '#C8E0F0', '#F4C8C8']), rough=0); L.ellipse(px + 30, py + 4, 4, 4, '#C9302C')
    L.tag('notice board')
    for k in range(3): fx = W * (0.7 + k * 0.1); L.rect(fx, H * 0.22, fx + W * 0.07, H * 0.3, '#2A2A2E', rough=0); L.rect(fx + 6, H * 0.22 + 6, fx + W * 0.07 - 6, H * 0.3 - 6, rng.choice(['#8A7A6A', '#6A7A8A', '#9A8A70']), rough=0)
    L.tag('framed photos of past keepers')
    L.rect(0, H * 0.8, W, H, '#C8C4BA' if not night else '#4A4A52', grad=0.3, light=LT, rough=0, mottle=0.1); [L.ellipse(rng.uniform(0, W), rng.uniform(H * 0.8, H), 3, 2, rng.choice(['#8A8478', '#E8E4DA'])) for _ in range(160)]; L.tag('terrazzo floor')
    L.rect(W * 0.86, H * 0.36, W * 0.97, H * 0.8, '#8A6A48', grad=0.3, light=LT, rough=0); L.ellipse(W * 0.88, H * 0.6, 6, 6, '#C8C8C8'); L.tag('office door')


def cctv(L, x, y, s, rec=True, static=False, rng=None):
    L.stroke([(x, y), (x - s * 0.5, y - s * 0.3)], '#5A5E64', s * 0.08); L.rect(x - s * 0.6, y - s * 0.45, x - s * 0.4, y - s * 0.15, '#4A4A50', rough=0)
    body = [(x - s * 0.1, y - s * 0.2), (x + s * 0.9, y - s * 0.1), (x + s * 0.9, y + s * 0.3), (x - s * 0.1, y + s * 0.25)]
    L.poly(body, '#E8E6E0', grad=0.45, light=LT, smooth=False); L.poly(ell_pts(x + s * 0.92, y + s * 0.1, s * 0.08, s * 0.16, 0, 12), '#1A1A1E'); L.ellipse(x + s * 0.93, y + s * 0.08, s * 0.04, s * 0.06, '#4A7AA8')
    L.ellipse(x + s * 0.1, y - s * 0.05, s * 0.05, s * 0.05, '#E83A3A' if rec else '#5A5A5A')
    if rec: L.glow(x + s * 0.1, y - s * 0.05, s * 0.3, '#FF4A4A', 0.5)
    L.tag('time-lapse camera')


def monitor(L, x, y, w, h, rng, static=False, content=None):
    L.rect(x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12, '#2A2A2E', grad=0.3, light=LT, rough=0); L.rect(x - 20, y + h / 2 + 12, x + 20, y + h / 2 + 50, '#2A2A2E', rough=0); L.rect(x - 70, y + h / 2 + 50, x + 70, y + h / 2 + 60, '#2A2A2E', rough=0)
    if static:
        L.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, '#8A8A8A', rough=0)
        for _ in range(260): px, py = rng.uniform(x - w / 2, x + w / 2 - 6), rng.uniform(y - h / 2, y + h / 2 - 3); L.rect(px, py, px + rng.uniform(3, 12), py + 3, rng.choice(['#FFFFFF', '#2A2A2A', '#C8C8C8']), rough=0)
        L.rect(x - w * 0.3, y - h * 0.08, x + w * 0.3, y + h * 0.08, '#1A1A1A', rough=0); L.tag('NO SIGNAL static')
    else:
        L.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, '#1E2A30', rough=0)
        if content: content(L, x, y, w, h)
    L.tag('monitor')
