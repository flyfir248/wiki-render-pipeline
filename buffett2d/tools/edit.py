#!/usr/bin/env python3
"""Edit stage for the Buffett documentary.

  python edit.py plan        # timeline from narration lengths -> cut/timeline.json + retimed manifests
  python edit.py render [-j 3] [shots...]   # compose each retimed shot -> cut/clips/<sid>.mp4
  python edit.py assemble    # clips + transitions + screen captions + grain -> cut/picture.mp4
  python edit.py audio       # narration + music bed + sfx -> cut/mix.wav
  python edit.py mux         # -> cut/buffett_final.mp4

Layer source: painted Krita layers in painted/<sid>/*.png (or .webp) override the code-painted
PNGs in shots/<sid>/ file by file, so the cut can be rebuilt as the laptop delivers scenes.
In-world lettering (certificate, quotation board, mill sign, newspaper, book, title card) is added
here as extra layers that ride the same parallax as their host layer; screen captions and
"Dramatized" tags are added in assemble.
"""
import json, os, sys, glob, shutil, subprocess, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

B = '/home/user/b2d'; CUT = f'{B}/cut'; WORK = f'{CUT}/shots'; CLIPS = f'{CUT}/clips'
FPS = 24; W, H = 1920, 1080
F = {'serif': '/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf', 'serifb': '/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf',
     'serifi': '/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf', 'dejab': '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',
     'libi': '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf', 'libb': '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'}
for k, v in list(F.items()):
    if not os.path.exists(v): F[k] = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'

SCENES = {n: sorted({os.path.basename(d) for d in glob.glob(f'{B}/shots/s{n}_*')}, key=lambda s: int(s.split('_')[1])) for n in range(1, 10)}
TRANS = {'1_1': 'dissolve', '1_2': 'cut', '1_4': 'dissolve', '1_5': 'morph', '1_6': 'whip', '2_1': 'dissolve', '2_4': 'dissolve',
         '3_5': 'dissolve', '3_6': 'dissolve', '4_3': 'dissolve', '4_7': 'wipe', '5_5': 'dissolve', '6_5': 'dissolve', '6_6': 'dissolve',
         '7_5': 'dissolve', '7_6': 'dissolve', '8_6': 'dissolve', '9_4': 'dissolve', '9_5': 'dissolve', '9_6': 'fade', '9_7': 'end'}
XLEN = {'cut': 0, 'dissolve': 0.8, 'morph': 1.2, 'whip': 0.4, 'wipe': 0.7, 'fade': 1.6, 'end': 0}
LEAD = {1: 1.0}; TAIL = {1: 3.2, 9: 2.0}   # scene 1 tail holds the main title; s9_7 is the end card after narration
DRAMA = {'s1_5', 's2_4', 's3_1', 's4_5', 's5_3', 's5_4', 's9_1'}
CAPTIONS = {  # screen captions: sid -> (text, start frac, end frac)
    's1_5': ('Omaha, Nebraska · 1940', 0.08, 0.6), 's2_1': ('Omaha · 1930', 0.1, 0.85), 's2_2': ('Howard Buffett', 0.15, 0.7),
    's2_4': ('Washington, D.C. · 1940s', 0.08, 0.7), 's2_5': ('Nebraska farmland · 40 acres', 0.15, 0.8), 's3_1': ('1942', 0.08, 0.6),
    's4_1': ('University of Nebraska · 1950', 0.1, 0.85), 's4_4': ('Columbia University · New York', 0.1, 0.8), 's4_5': ('Benjamin Graham', 0.12, 0.6),
    's4_7': ('Graham-Newman · New York · 1954', 0.1, 0.75), 's5_1': ('Omaha · 1956', 0.1, 0.85), 's5_3': ('$105,000 from family and friends', 0.2, 0.85),
    's5_4': ('Charlie Munger · 1959', 0.12, 0.7), 's5_5': ('“Wonderful companies at fair prices”', 0.35, 0.9), 's6_1': ('New England · 1962', 0.1, 0.85),
    's6_4': ('1965', 0.1, 0.6), 's7_1': ('Coca-Cola', 0.15, 0.85), 's7_2': ('American Express', 0.15, 0.85), 's7_3': ('Railroads', 0.15, 0.85),
    's7_4': ('Furniture · Candy · Utilities', 0.15, 0.85), 's7_5': ('Apple', 0.15, 0.85), 's8_1': ('Annual meeting · Omaha', 0.1, 0.8),
    's8_2': ('Warren Buffett & Charlie Munger', 0.12, 0.7), 's8_3': ('The Omaha house, bought in 1958', 0.12, 0.85), 's8_6': ('The Giving Pledge · 2010', 0.12, 0.85),
    's9_1': ('May 2025', 0.08, 0.6), 's9_3': ('Greg Abel · chief executive from January 2026', 0.15, 0.75)}
MAIN_TITLE = ('s1_6', 'THE BOY WHO', 'UNDERSTOOD MONEY')


def text_png(path, lines, size=(1200, 300), color='#2E2A24', align='center', rough=0.35, rot=0.0, shadow=None):
    """lines: [(text, font_key, px), ...] stacked vertically; painterly edge: slight blur + alpha grain."""
    im = Image.new('RGBA', size, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fonts = [ImageFont.truetype(F[k], px) for _, k, px in lines]
    hs = [d.textbbox((0, 0), t, font=f)[3] - d.textbbox((0, 0), t, font=f)[1] for (t, _, _), f in zip(lines, fonts)]
    gap = 0.35 * max(px for _, _, px in lines); y = (size[1] - (sum(hs) + gap * (len(lines) - 1))) / 2
    for (t, k, px), f, h in zip(lines, fonts, hs):
        bb = d.textbbox((0, 0), t, font=f); w = bb[2] - bb[0]
        x = (size[0] - w) / 2 if align == 'center' else 10
        if shadow: d.text((x - bb[0] + 3, y - bb[1] + 3), t, font=f, fill=shadow)
        d.text((x - bb[0], y - bb[1]), t, font=f, fill=color); y += h + gap
    if rough:
        a = np.asarray(im).astype(np.float32); rng = np.random.default_rng(len(path))
        n = rng.random(a.shape[:2]).astype(np.float32)
        a[..., 3] *= np.clip(1 - rough * (n > 0.72) * 0.9, 0, 1)
        im = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=False)
    im.save(path)


def world_text(sid, man, sd, dur):
    """In-world lettering as layers glued to their host layer (same depth, offset pos)."""
    def host(src):
        for L in man['layers']:
            if L['src'] == src: return L
    def add(src, name, x, y, extra=None):
        h = host(src); L = dict(src=name, layer='HERO', depth=h['depth'] + 0.0005, pos=[h['pos'][0] + x, h['pos'][1] + y], objects=['lettering'])
        if h.get('blur'): L['blur'] = h['blur']
        if h.get('path'): L['path'] = [[k[0], k[1] + x, k[2] + y] for k in h['path']]
        L.update(extra or {}); man['layers'].append(L)
    if sid == 's3_2':
        text_png(f'{sd}/txt_cert.png', [('CITIES SERVICE COMPANY', 'serifb', 64), ('PREFERRED STOCK', 'serif', 40), ('THREE SHARES', 'serifi', 34)], (980, 300), '#3E5A4A')
        add('cert.png', 'txt_cert.png', 400, 290)
    if sid in ('s3_3', 's3_4', 's3_5'):
        bgsrc = 'bg.png' if sid == 's3_3' else '../s3_3/bg.png'
        text_png(f'{sd}/txt_name.png', [('CITIES SVC PFD', 'serifb', 56)], (560, 70), '#F2EDE0', rough=0.5)
        add(bgsrc, 'txt_name.png', 190, 218)
        seq = {'s3_3': ['38', '35', '31', '29', '27'], 's3_4': ['27', '33', '38', '40'], 's3_5': ['40', '62', '95', '140', '202']}[sid]
        names = []
        for i, p in enumerate(seq):
            n = f'txt_px{i}.png'; text_png(f'{sd}/{n}', [(p, 'serifb', 64)], (270, 70), '#F6E7A8' if sid != 's3_3' else '#F2B0A0', rough=0.5); names.append(n)
        k = len(seq); sched = [[round(dur * (0.1 + 0.75 * i / (k - 1)), 2), i] for i in range(k)]; sched[0][0] = 0
        add(bgsrc, names[0], 190 + 2 * 287, 218, dict(frames=names, schedule=sched))
    if sid == 's4_2':
        text_png(f'{sd}/txt_book.png', [('THE INTELLIGENT', 'serifb', 34), ('INVESTOR', 'serifb', 44), ('Benjamin Graham', 'serifi', 24)], (380, 200), '#EFE6D2', rot=4)
        add('warren.png', 'txt_book.png', 420, 900)
    if sid == 's6_3':
        text_png(f'{sd}/txt_sign.png', [('BERKSHIRE HATHAWAY', 'dejab', 112)], (1640, 300), '#3A2E26', rough=0.6)
        add('sign.png', 'txt_sign.png', 80, 100)
    if sid == 's6_5':
        text_png(f'{sd}/txt_float.png', [('FLOAT', 'serifb', 54)], (260, 70), '#F2EDE0', rough=0.3)
        add('float.png', 'txt_float.png', 860, 355)
    if sid == 's9_2':
        text_png(f'{sd}/txt_head.png', [('ABEL SUCCEEDS BUFFETT', 'libb', 76)], (1100, 130), '#1E1C1A', rot=-1.9, rough=0.25)
        add('paper.png', 'txt_head.png', 540, 275)
    if sid == 's9_7':
        text_png(f'{sd}/txt_title.png', [('Warren Buffett', 'serifb', 120), ('1930 – 2026', 'serif', 64), ('The boy who understood money', 'serifi', 40)], (1180, 440), '#3A2E26', rough=0.25)
        add('frame.png', 'txt_title.png', 560, 380, dict(show=[0.4, dur + 5], fade=0.8))


def scale_times(man, f):
    man['duration'] = round(man['duration'] * f, 3)
    if man.get('camera', {}).get('keys'): man['camera']['keys'] = [[k[0] * f] + k[1:] for k in man['camera']['keys']]
    for L in man['layers']:
        if L.get('path'): L['path'] = [[k[0] * f] + k[1:] for k in L['path']]
        if L.get('schedule'): L['schedule'] = [[k[0] * f, k[1]] for k in L['schedule']]
        if L.get('blinks'): L['blinks'] = [b * f for b in L['blinks']]
    for a in man.get('atmo', []):
        if a['kind'] == 'shafts': a['opacity'] = a.get('opacity', 0.6) * 0.7   # keep shafts off faces
    return man


def stage_layers():
    """cut/shots/<sid>/ = code PNGs, overridden by painted ones where they exist."""
    os.makedirs(WORK, exist_ok=True); n_p = 0
    for d in sorted(glob.glob(f'{B}/shots/*/')):
        sid = os.path.basename(d.rstrip('/')); od = f'{WORK}/{sid}'; os.makedirs(od, exist_ok=True)
        for p in glob.glob(f'{d}*.png'):
            if os.path.basename(p) == 'stills.png': continue
            dst = f'{od}/{os.path.basename(p)}'
            if not os.path.exists(dst) or os.path.islink(dst):
                if os.path.lexists(dst): os.remove(dst)
                os.symlink(p, dst)
        for p in glob.glob(f'{B}/painted/{sid}/*'):
            name = os.path.splitext(os.path.basename(p))[0] + '.png'; dst = f'{od}/{name}'
            if os.path.lexists(dst): os.remove(dst)
            Image.open(p).convert('RGBA').save(dst); n_p += 1
    return n_p


def plan():
    n_p = stage_layers()
    tm = json.load(open(f'{B}/audio/timing.json'))
    tl = []; t = 0.0
    for n in range(1, 10):
        shots = SCENES[n]; ad = tm[str(n)]['duration']
        main = [s for s in shots if s != 's9_7']
        target = LEAD.get(n, 0.5) + ad + TAIL.get(n, 1.0)
        base = sum(json.load(open(f'{B}/shots/{s}/shot.json'))['duration'] for s in main); f = target / base
        scene_start = t
        for s in shots:
            man = json.load(open(f'{B}/shots/{s}/shot.json'))
            ff = f if s != 's9_7' else 6.0 / man['duration']
            tr = TRANS.get(s[1:], 'cut'); x = XLEN[tr]
            man = scale_times(man, ff); d = man['duration']
            man['duration'] = round(d + x, 3)   # render the overlap tail
            sd = f'{WORK}/{s}'; world_text(s, man, sd, d)
            json.dump(man, open(f'{sd}/shot_edit.json', 'w'), indent=1)
            tl.append(dict(sid=s, scene=n, start=round(t, 3), dur=round(d, 3), trans=tr, xlen=x, scale=round(ff, 3)))
            t += d
        tl[-1 if n < 9 else -1]['scene_end'] = round(t, 3)
        for e in tl:
            if e['scene'] == n: e['narr_at'] = round(scene_start + LEAD.get(n, 0.5), 3)
    json.dump(dict(total=round(t, 2), painted_layers=n_p, shots=tl), open(f'{CUT}/timeline.json', 'w'), indent=1)
    print(f'timeline {t:.1f}s ({int(t // 60)}:{t % 60:04.1f}), {len(tl)} shots, painted layers used: {n_p}')


def render(only=None, jobs=3):
    tl = json.load(open(f'{CUT}/timeline.json'))['shots']; os.makedirs(CLIPS, exist_ok=True)
    todo = [e['sid'] for e in tl if (not only or e['sid'] in only)]
    procs = []
    for s in todo:
        while len([p for p in procs if p.poll() is None]) >= jobs:
            import time; time.sleep(2)
        log = open(f'{CLIPS}/{s}.log', 'w')
        procs.append(subprocess.Popen([sys.executable, f'{B}/compose2d.py', f'{WORK}/{s}/shot_edit.json', '--out', f'{CLIPS}/{s}.mp4'], stdout=log, stderr=subprocess.STDOUT))
    for p in procs: p.wait()
    print('rendered', len(todo))


class Reader:
    def __init__(self, path):
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return self.last
    def close(self): self.p.stdout.close(); self.p.wait()


def caption_png(text, kind):
    if kind == 'drama':
        f = ImageFont.truetype(F['serifi'], 30); im = Image.new('RGBA', (300, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((4, 6, 230, 54), 8, fill=(30, 26, 22, 120)); d.text((22, 12), 'Dramatized', font=f, fill=(242, 234, 216, 235)); return im
    if kind == 'title':
        a, b = text; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        f1 = ImageFont.truetype(F['serifb'], 92); f2 = ImageFont.truetype(F['serifb'], 120)
        for t, f, y in ((a, f1, 380), (b, f2, 490)):
            bb = d.textbbox((0, 0), t, font=f); x = (W - bb[2] + bb[0]) / 2
            d.text((x + 4, y + 4), t, font=f, fill=(20, 16, 12, 150)); d.text((x, y), t, font=f, fill=(246, 238, 220, 255))
        return im.filter(ImageFilter.GaussianBlur(0.6))
    f = ImageFont.truetype(F['serif'], 42); tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    bb = tmp.textbbox((0, 0), text, font=f); w = bb[2] - bb[0] + 60; im = Image.new('RGBA', (w + 20, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((10, 14, w + 10, 80), fill=(239, 230, 210, 225)); d.rectangle((10, 14, 16, 80), fill=(110, 70, 44, 255))
    d.text((40 - bb[0], 47 - (bb[3] + bb[1]) / 2), text, font=f, fill=(58, 46, 38, 255))
    a = np.asarray(im).astype(np.float32); n = np.random.default_rng(len(text)).random(a.shape[:2])
    a[..., 3] *= np.where((n > 0.93) & (a[..., 3] > 200) & (a[..., 0] > 200), 0.75, 1.0)
    return Image.fromarray(a.astype(np.uint8))


def over(frame, im, x, y, op):
    if op <= 0: return frame
    a = np.asarray(im).astype(np.float32) / 255; h, w = a.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    sub = a[y0 - y:y1 - y, x0 - x:x1 - x]; al = sub[..., 3:4] * op
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - al) + sub[..., :3] * 255 * al
    return frame


def assemble(out=None):
    out = out or f'{CUT}/picture.mp4'; tl = json.load(open(f'{CUT}/timeline.json')); shots = tl['shots']; total = tl['total']
    N = int(round(total * FPS))
    enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-tune', 'grain', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    rng = np.random.default_rng(7); grain = (rng.normal(0, 1, (H + 64, W + 64)).astype(np.float32))
    grain = np.asarray(Image.fromarray(((grain * 18) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32) - 128
    caps = {}
    for e in shots:
        s = e['sid']
        if s in CAPTIONS: t, a, b = CAPTIONS[s]; caps[s] = (caption_png(t, 'cap'), e['start'] + a * e['dur'], e['start'] + b * e['dur'])
    drama = {e['sid']: (caption_png(None, 'drama'), e['start'] + 0.3, e['start'] + min(e['dur'] - 0.3, 4.5)) for e in shots if e['sid'] in DRAMA}
    te = [e for e in shots if e['sid'] == MAIN_TITLE[0]][0]; title = (caption_png(MAIN_TITLE[1:], 'title'), te['start'] + te['dur'] - 3.6, te['start'] + te['dur'] + 0.4)
    readers = {}; fstart = {e['sid']: int(round(e['start'] * FPS)) for e in shots}
    def get(e, f):
        s = e['sid']
        if s not in readers: readers[s] = Reader(f'{CLIPS}/{s}.mp4'); readers[s].pos = fstart[s]
        r = readers[s]
        while r.pos <= f: r.next(); r.pos += 1
        return r.last
    def fade(t, a, b, d=0.5): return float(np.clip(min((t - a) / d, (b - t) / d), 0, 1))
    for f in range(N):
        t = f / FPS
        i = max(k for k, e in enumerate(shots) if fstart[e['sid']] <= f)
        e = shots[i]; fr = get(e, f).astype(np.float32)
        if i > 0:   # inside the previous shot's transition tail?
            p = shots[i - 1]; x = p['xlen']; into = t - e['start']
            if x > 0 and into < x:
                pf = get(p, f).astype(np.float32); k = into / x; k = k * k * (3 - 2 * k)
                if p['trans'] in ('dissolve', 'morph'): fr = pf * (1 - k) + fr * k
                elif p['trans'] == 'whip':
                    sh = int(k * W * 0.5); a_ = np.roll(pf, sh, 1); b_ = np.roll(fr, sh - int(W * 0.5), 1)
                    fr = cv2blur(a_ * (1 - k) + b_ * k)
                elif p['trans'] == 'wipe':
                    edge = (np.arange(W)[None, :, None] - (k * 1.3 - 0.15) * W) / 120.0; m = np.clip(0.5 - edge, 0, 1); fr = pf * (1 - m) + fr * m
                elif p['trans'] == 'fade':
                    fr = pf * max(0, 1 - 2 * k) if k < 0.5 else fr * (2 * k - 1)
            if (x == 0 or into >= x) and p['sid'] in readers: readers.pop(p['sid']).close()
        if t > total - 1.6: fr *= max(0, (total - t) / 1.6)
        for s, (im, a, b) in caps.items():
            if a - 0.6 <= t <= b + 0.6: fr = over(fr, im, 70, H - 170, fade(t, a, b, 0.6))
        for s, (im, a, b) in drama.items():
            if a - 0.5 <= t <= b + 0.5: fr = over(fr, im, W - 290, 40, fade(t, a, b))
        if title[1] - 0.8 <= t <= title[2] + 0.8: fr = over(fr, title[0], 0, 0, fade(t, title[1], title[2], 0.8))
        if f % 2 == 0: ox, oy = rng.integers(0, 64, 2)
        fr += grain[oy:oy + H, ox:ox + W, None] * 0.35
        enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
        if f % 1200 == 0: print(f'{t:.0f}s / {total:.0f}s', flush=True)
    for r in readers.values(): r.close()
    enc.stdin.close(); enc.wait(); print('picture', out)


def cv2blur(a):
    import cv2
    return cv2.blur(a, (41, 1))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'plan': plan()
    elif cmd == 'render':
        args = sys.argv[2:]; j = 3
        if args[:1] == ['-j']: j = int(args[1]); args = args[2:]
        render(args or None, j)
    elif cmd == 'assemble': assemble()


def audio():
    """narration + per-scene synthesised music (ducked under the voice) + a few effects -> cut/mix.wav (44.1 kHz stereo)."""
    sys.path.insert(0, '/home/user/FacelessYT')
    from fyt import music, sfx
    R = music.RATE; tl = json.load(open(f'{CUT}/timeline.json')); total = tl['total']; N = int(total * R) + R
    def rd(p):
        with wave.open(p) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768; sr = w.getframerate(); ch = w.getnchannels()
        a = a.reshape(-1, ch).mean(1) if ch > 1 else a
        if sr != R: a = np.interp(np.arange(int(len(a) * R / sr)) / R, np.arange(len(a)) / sr, a)
        return a
    voice = np.zeros(N, np.float32)
    starts = {}
    for e in tl['shots']: starts.setdefault(e['scene'], e['narr_at'])
    for n in range(1, 10):
        a = rd(f'{B}/audio/s{n}.wav'); i = int(starts[n] * R); voice[i:i + len(a)] += a[:N - i]
    voice *= 0.95 / max(1e-6, np.abs(voice).max())
    # music: one track per scene, 2 s crossfades
    MOOD = {1: 'curious', 2: 'playful', 3: 'tense', 4: 'curious', 5: 'uplifting', 6: 'tense', 7: 'uplifting', 8: 'playful', 9: 'somber'}
    mus = np.zeros((N, 2), np.float32); sc = {}
    for e in tl['shots']: sc.setdefault(e['scene'], [e['start'], e['start']]); sc[e['scene']][1] = e['start'] + e['dur']
    os.makedirs(f'{CUT}/music', exist_ok=True)
    for n, (a0, a1) in sc.items():
        p = f'{CUT}/music/m{n}.wav'; music.write(p, a1 - a0 + 4, seed=100 + n, mood=MOOD[n])
        with wave.open(p) as w: m = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768
        i = max(0, int((a0 - 1) * R)); L = min(len(m), N - i); env = np.ones(L, np.float32); x = int(2 * R)
        env[:x] = np.linspace(0, 1, x); env[-x:] = np.linspace(1, 0, x)
        mus[i:i + L] += m[:L] * env[:, None]
    # ducking: envelope of the voice, attack 50 ms, release 600 ms
    env = np.abs(voice); k = int(0.05 * R)
    env = np.convolve(env, np.ones(k) / k, 'same'); rel = np.exp(-1 / (0.6 * R)); out = np.empty_like(env); v = 0.0
    for j in range(0, len(env), 256):
        blk = env[j:j + 256].max(); v = max(blk, v * rel ** 256); out[j:j + 256] = v
    duck = np.clip(1 - out / 0.03, 0, 1)
    gain = 0.03 + 0.08 * duck            # music ~-20 dB under the voice, ~-11 dB in the gaps
    mus *= gain[:, None]
    # effects
    rng = np.random.default_rng(3); fx = np.zeros(N, np.float32)
    def put(t, a, g=0.5):
        i = int(t * R); L = min(len(a), N - i); fx[i:i + L] += a[:L] * g
    for e in tl['shots']:
        if e['trans'] in ('whip', 'wipe'): put(e['start'] + e['dur'] - 0.25, sfx.whoosh(rng), 0.35)
        if e['sid'] in ('s3_3', 's3_4', 's3_5'):
            man = json.load(open(f'{WORK}/{e["sid"]}/shot_edit.json'))
            for L_ in man['layers']:
                if L_['src'].startswith('txt_px'):
                    for st, _ in L_['schedule'][1:]: put(e['start'] + st, sfx.tick(rng), 0.4)
        if e['sid'] in ('s3_3', 's3_4', 's3_5', 's8_1', 's8_2', 's9_1', 's5_4'):   # soft crowd/room murmur
            n_ = int(e['dur'] * R); b = np.convolve(rng.normal(0, 1, n_), np.ones(60) / 60, 'same').astype(np.float32)
            b *= 0.06 * np.minimum(1, np.minimum(np.arange(n_), n_ - np.arange(n_)) / (0.5 * R)); put(e['start'], b, 1.0)
    te = [e for e in tl['shots'] if e['sid'] == MAIN_TITLE[0]][0]; put(te['start'] + te['dur'] - 3.6, sfx.chime(rng), 0.35)
    e9 = [e for e in tl['shots'] if e['sid'] == 's9_7'][0]; put(e9['start'] + 0.4, sfx.chime(rng), 0.3)
    np.save(f'{CUT}/stem_voice.npy', voice); np.save(f'{CUT}/stem_music.npy', mus.mean(1)); np.save(f'{CUT}/stem_fx.npy', fx)
    mix = mus + (voice + fx)[:, None]
    fo = int(1.6 * R); end = int(total * R); mix[end - fo:end] *= np.linspace(1, 0, fo)[:, None]; mix[end:] = 0
    mix *= 0.89 / max(1e-6, np.abs(mix).max())
    with wave.open(f'{CUT}/mix.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix[:end] * 32767).astype('<i2').tobytes())
    print('mix', f'{CUT}/mix.wav', round(end / R, 1), 's')


def mux():
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{CUT}/picture.mp4', '-i', f'{CUT}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-movflags', '+faststart', '-shortest', f'{CUT}/buffett_final.mp4'], check=True)
    print('final', f'{CUT}/buffett_final.mp4')


if __name__ == '__main__' and sys.argv[1] in ('audio', 'mux'):
    {'audio': audio, 'mux': mux}[sys.argv[1]]()
