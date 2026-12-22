"""Krita Shorts studio runner (v2 method): image-model references -> Krita-painted layers -> composited 9:16 Short.

  python make_short.py <spec.json> tts        # narration (Kokoro am_michael) -> audio/vo.wav + timing.json
  python make_short.py <spec.json> chars      # turnaround refs per character (front, 3/4, side, back) + model sheet
  python make_short.py <spec.json> gen [sid]  # ComfyUI references per layer (resumable) -> raw/<sid>/<layer>.png (+ keyed)
  python make_short.py <spec.json> ops [sid]  # refs -> Krita paint programs shots/<sid>/<layer>.ops.json + previews + shot.json
  python make_short.py <spec.json> animatic   # compose from previews, no Krita (fast check of timing and framing)
  python make_short.py <spec.json> paint      # Krita paints every ops file (heat-aware, resumable; paint_scene.py)
  python make_short.py <spec.json> final      # compose with painted layers -> exports/<project>_9x16_<date>.mp4

Project folder = the spec's folder. Uses comfy.py, pose.py, img2ops.py, compose2d.py, paint.py next to this file.
Rules: SD 1.5 only, batch 1, one job at a time (render.lock is taken by the caller), everything on D:.
"""
import json, os, sys, subprocess, shutil, glob, wave, time, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SPEC = os.path.abspath(sys.argv[1]); STEP = sys.argv[2]; ONLY = sys.argv[3:]
S = json.load(open(SPEC, encoding='utf-8')); P = os.path.dirname(SPEC)
FW, FH, FPS = 1080, 1920, 24
PAINTER = os.environ.get('K2D_PAINTER', r'D:\BlenderWorkspace\04_PIPELINES\krita2d\paint_scene.py')
KOKORO = os.environ.get('KOKORO_DIR', r'D:\BlenderWorkspace\09_CACHE\kokoro')
FONT = next((f for f in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(f)), None)
FONT_BLACK = next((f for f in ('C:/Windows/Fonts/seguibl.ttf', 'C:/Windows/Fonts/ariblk.ttf', FONT) if f and os.path.exists(f)), FONT)


def log(*a):
    line = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a); print(line, flush=True)
    open(os.path.join(P, 'make_short.log'), 'a', encoding='utf-8').write(line + '\n')


def shots():
    return [s for s in S['shots'] if not ONLY or s['id'] in ONLY]


# ------------------------------------------------------------------ narration
def tts():
    from kokoro_onnx import Kokoro
    m = Kokoro(os.path.join(KOKORO, 'kokoro-v1.0.onnx'), os.path.join(KOKORO, 'voices-v1.0.bin')); SR = 24000
    parts, t, timing = [], 0.0, []
    for i, ln in enumerate(S['lines']):
        a, _ = m.create(ln['say'], voice=S.get('voice', 'am_michael'), speed=S.get('speed', 1.15), lang='en-us'); a = a.astype(np.float32)
        timing.append(dict(line=i, start=round(t, 3), end=round(t + len(a) / SR, 3), show=ln.get('show', ln['say'])))
        parts.append(a); t += len(a) / SR
        g = ln.get('gap', 0.12); parts.append(np.zeros(int(g * SR), np.float32)); t += g
    a = np.concatenate(parts); os.makedirs(f'{P}/audio', exist_ok=True)
    with wave.open(f'{P}/audio/vo.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a / np.abs(a).max() * 0.95, -1, 1) * 32767).astype('<i2').tobytes())
    json.dump(timing, open(f'{P}/audio/timing.json', 'w'), indent=1); log('tts', round(t, 2), 's')


def durations():
    tm = json.load(open(f'{P}/audio/timing.json')); out = {}
    ends = {x['line']: x for x in tm}
    by_line = {}
    for s in S['shots']: by_line.setdefault(s['line'], []).append(s)
    for li, ss in by_line.items():
        x = ends[li]; nxt = ends.get(li + 1); span = (nxt['start'] if nxt else x['end'] + S.get('tail', 0.6)) - x['start']
        tot = sum(s.get('share', 1) for s in ss); t0 = x['start']
        for s in ss:
            d = span * s.get('share', 1) / tot; out[s['id']] = (round(t0, 3), round(d, 3)); t0 += d
    return out


# ------------------------------------------------------------------ references
def char_prompt(cid, view='front view'):
    c = S['characters'][cid]
    return f"{c['desc']}, {view}, full body, standing, plain flat light grey background, character model sheet"


def chars():
    import comfy, pose, img2ops
    for cid, c in S['characters'].items():
        d = f'{P}/chars/{cid}'; os.makedirs(d, exist_ok=True)
        views = [('front', 'front view', 'stand_front'), ('34', 'three-quarter view', 'stand_34'), ('side', 'side view, profile', None), ('back', 'back view, from behind', None)]
        for name, vw, pz in views:
            out = f'{d}/{name}.png'
            if os.path.exists(out): continue
            pp = pose.draw(pose.POSES[pz], f'{d}/{name}_pose.png') if pz else None
            ref = f'{d}/front_key.png' if name != 'front' else None
            dt = comfy.gen(char_prompt(cid, vw), out, 512, 768, c.get('seed', 7), ref=ref, ref_weight=0.75, pose=pp, two_pass=bool(ref and pp))
            rgba = img2ops.key_background(img2ops.load(out))
            Image.fromarray((rgba * 255).astype(np.uint8), 'RGBA').save(f'{d}/{name}_key.png'); log('char', cid, name, f'{dt:.0f}s')
        ims = [Image.open(f'{d}/{n}.png').convert('RGB') for n, _, _ in views]
        sheet = Image.new('RGB', (512 * 4, 830), (236, 232, 224)); dr = ImageDraw.Draw(sheet)
        for i, im in enumerate(ims): sheet.paste(im, (512 * i, 0)); dr.text((512 * i + 20, 780), views[i][1].upper(), fill=(40, 30, 28), font=ImageFont.truetype(FONT, 28))
        sheet.save(f'{d}/model_sheet_{cid}_v001.png'); log('model sheet', cid)


def gen():
    import comfy, pose, img2ops
    for s in shots():
        for L in s['layers']:
            if 'prompt' not in L: continue
            frames = L.get('poses') or [None]
            for fi, pz in enumerate(frames):
                nm = L['name'] if len(frames) == 1 else f"{L['name']}{fi}"
                out = f"{P}/raw/{s['id']}/{nm}.png"
                if os.path.exists(out): continue
                gw, gh = L.get('gen') or ((512, 768) if L['size'][1] >= L['size'][0] else (768, 512))
                prompt = L['prompt']; ref = None
                if L.get('char'):
                    prompt = f"{S['characters'][L['char']]['desc']}, {prompt}"; ref = f"{P}/chars/{L['char']}/front_key.png"
                if L.get('key'): prompt += ', isolated on a plain flat light grey background'
                pp = pose.draw(pose.POSES[pz] if isinstance(pz, str) else pz, out[:-4] + '_pose.png', gw, gh) if pz else None
                seed = L.get('seed', 100 + fi) if not L.get('lock_seed') else L.get('seed', 100)
                try:
                    dt = comfy.gen(prompt, out, gw, gh, seed, ref=ref, ref_weight=L.get('ref_weight', 0.7), pose=pp,
                                   pose_strength=L.get('pose_strength', 0.85), two_pass=bool(ref and pp))
                except Exception as e:
                    log('gen FAIL', s['id'], nm, str(e)[:300]); raise
                log('gen', s['id'], nm, f'{dt:.0f}s')


def ops():
    import img2ops
    dur = durations() if os.path.exists(f'{P}/audio/timing.json') else {}
    for s in shots():
        sd = f"{P}/shots/{s['id']}"; os.makedirs(sd, exist_ok=True); layers = []
        for L in s['layers']:
            frames = L.get('poses') or [None]
            names = [L['name']] if len(frames) == 1 else [f"{L['name']}{i}" for i in range(len(frames))]
            if 'borrow' in L:
                b = L['borrow']; names = [f"../{b}/{n}" for n in names]
            else:
                for nm in names:
                    src = f"{P}/raw/{s['id']}/{nm}.png"
                    if not os.path.exists(src): log('missing ref', src); continue
                    rgba = img2ops.load(src)
                    if L.get('key'): rgba = img2ops.key_background(rgba)
                    W, H = L['size']
                    o = img2ops.to_ops(rgba, W, H, L.get('colors', 16 if L['kind'] in ('BG', 'MID') else 14), L.get('lines', 0.55), True, nm)
                    o['objects'] = L.get('objects', [nm])
                    json.dump(o, open(f'{sd}/{nm}.ops.json', 'w')); img2ops.preview(o, f'{sd}/{nm}.png')
            spec = dict(src=names[0] + '.png', layer=L['kind'], depth=L['depth'], pos=L['pos'], objects=L.get('objects', [L['name']]))
            if len(names) > 1: spec['frames'] = [n + '.png' for n in names]
            for k in ('scale', 'path', 'blur', 'sway', 'bob', 'schedule', 'fps', 'blinks', 'show', 'fade', 'opacity'):
                if k in L: spec[k] = L[k]
            layers.append(spec)
        d = dur.get(s['id'], (0, s.get('dur', 3.0)))[1]
        cam = [[k[0] * d if k[0] <= 1.0 else k[0], *k[1:]] for k in s['camera']]   # camera key times may be fractions of the shot
        man = dict(name=f"{s['id']} {s.get('purpose', '')}", size=[FW, FH], fps=FPS, duration=d, shot_size=s['size'], camera=dict(keys=cam),
                   layers=layers, atmo=s.get('atmo', []), grade=s.get('grade', {'contrast': 1.04}), vignette=s.get('vignette', 0.22))
        json.dump(man, open(f'{sd}/shot.json', 'w'), indent=1); log('ops', s['id'], f'{d:.2f}s', len(layers), 'layers')


def paint():
    env = dict(os.environ, K2D_REPO=P, K2D_OUT=f'{P}/painted')
    r = subprocess.run([sys.executable, PAINTER] + [s['id'] for s in S['shots'] if any('prompt' in L for L in s['layers'])], env=env)
    log('paint exit', r.returncode)


# ------------------------------------------------------------------ assembly (captions, emphasis type, sound)
def font(sz, black=False): return ImageFont.truetype(FONT_BLACK if black else FONT, sz)


def caption_chunks():
    """phrase-complete caption groups: split on punctuation, then at most 4 words, never ending on a weak word"""
    WEAK = {'a', 'an', 'the', 'of', 'to', 'in', 'on', 'and', 'or', 'with', 'at', 'for', 'from', 'its', "it's", 'their', 'his', 'her', 'by'}
    out = []
    for x in json.load(open(f'{P}/audio/timing.json')):
        phrases = [p.strip() for p in re.split(r'(?<=[.,?!;:])\s+', x['show']) if p.strip()]
        groups = []
        for ph in phrases:
            w = ph.split()
            while w:
                n = min(4, len(w))
                while n > 1 and w[n - 1].lower().strip('.,?!') in WEAK and n < len(w): n -= 1
                if len(w) - n == 1: n = len(w) if len(w) <= 5 else n - 1   # no orphan word
                groups.append(' '.join(w[:n])); w = w[n:]
        tot = sum(len(g) for g in groups); a = x['start']
        for g in groups:
            b = a + (x['end'] - x['start']) * len(g) / tot; out.append((a, b, g.upper().rstrip('.,;:'))); a = b
    return out


def outlined(d, xy, txt, f, fill, sw, anchor='mm'):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=(24, 16, 12), anchor=anchor)


def fit(d, txt, size, maxw, black=False):
    while size > 28 and d.textlength(txt, font=font(size, black)) > maxw: size -= 2
    return font(size, black)


def final(use_painted=True):
    W = f'{P}/work'; shutil.rmtree(f'{W}/shots', ignore_errors=True); shutil.copytree(f'{P}/shots', f'{W}/shots')
    n = 0
    if use_painted:
        for p in glob.glob(f'{P}/painted/*/*.png'):
            if p.endswith('.v1.png'): continue
            sid = os.path.basename(os.path.dirname(p)); shutil.copy(p, f'{W}/shots/{sid}/{os.path.basename(p)}'); n += 1
    log('final: painted layers used', n)
    order = [s['id'] for s in S['shots']]; clips = []
    for sid in order:
        out = f'{W}/{sid}.mp4'
        r = subprocess.run([sys.executable, f'{HERE}/compose2d.py', f'{W}/shots/{sid}/shot.json', '--out', out], capture_output=True, text=True)
        dl = [l for l in r.stdout.strip().splitlines() if l.startswith('density')]
        log(sid, ' | '.join(dl) if dl else r.stderr[-300:]); clips.append(out)
    open(f'{W}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in clips))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-c', 'copy', f'{W}/raw.mp4'], check=True)
    dur = durations(); total = sum(d for _, d in dur.values())
    starts = {sid: dur[sid][0] for sid in order}
    chunks = caption_chunks(); hook = S.get('hook', []); emph = S.get('emphasis', []); drama = set(S.get('dramatized', []))
    for e in emph:   # shot-anchored emphasis: show from 0.25 s into the shot for up to 2.2 s
        if 'shot' in e and 't0' not in e:
            a, dd = dur[e['shot']]; e['t0'] = a + 0.25; e['t1'] = a + min(dd - 0.1, 2.45)
        if e.get('color') == 'blue': e['box'] = (38, 96, 168)
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', f'{W}/raw.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', f'{W}/picture.mp4'], stdin=subprocess.PIPE)
    f = 0; CX = int(FW * 0.45)
    while True:
        buf = dec.stdout.read(FW * FH * 3)
        if len(buf) < FW * FH * 3: break
        t = f / FPS; im = Image.frombytes('RGB', (FW, FH), buf); d = ImageDraw.Draw(im)
        if t < S.get('hook_until', 2.2) and hook:   # hook text: y 12-32%, 2 lines, second line accent
            for i, ln in enumerate(hook):
                fnt = fit(d, ln, 96, FW * 0.76, black=True)
                outlined(d, (CX, int(FH * (0.165 + 0.068 * i))), ln, fnt, (255, 214, 102) if i == 0 else (255, 255, 255), 10)
        for e in emph:   # emphasis type: one fact per beat, designed tag in the subject band
            if e['t0'] <= t < e['t1']:
                u = min(1, (t - e['t0']) / 0.18); fnt = font(int(130 * (0.85 + 0.15 * u)), True)
                y = int(FH * e.get('y', 0.40)); tw = d.textlength(e['text'], font=fnt)
                d.rounded_rectangle([CX - tw / 2 - 36, y - 92, CX + tw / 2 + 36, y + 92], 26, fill=tuple(e.get('box', (200, 50, 43))))
                d.text((CX, y), e['text'], font=fnt, fill=(255, 248, 232), anchor='mm')
                if e.get('sub'): outlined(d, (CX, y + 130), e['sub'], font(46), (255, 255, 255), 6)
        for a, b, x in chunks:
            if a <= t < b: outlined(d, (CX, int(FH * 0.665)), x, fit(d, x, 74, FW * 0.76), (255, 255, 255), 8); break
        cur = [sid for sid in order if starts[sid] <= t + 1e-6][-1]
        if cur in drama:
            fnt = font(34); tw = d.textlength('DRAMATIZATION', font=fnt)
            d.rounded_rectangle([60, int(FH * 0.125) - 30, 60 + tw + 36, int(FH * 0.125) + 30], 14, fill=(24, 16, 12))
            d.text((78, int(FH * 0.125)), 'DRAMATIZATION', font=fnt, fill=(255, 214, 102), anchor='lm')
        enc.stdin.write(im.tobytes()); f += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    # sound: narration + original synthesised music (fyt.music, mood from the spec) + ambient bed, ducked under the voice
    SR = 44100; w = wave.open(f'{P}/audio/vo.wav'); vo = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768; vsr = w.getframerate()
    vo = np.interp(np.arange(int(len(vo) * SR / vsr)) / SR, np.arange(len(vo)) / vsr, vo)
    N = int(total * SR); voice = np.zeros(N, np.float32); voice[:min(N, len(vo))] = vo[:N]
    tt = np.arange(N) / SR; rng = np.random.default_rng(5)
    wind = np.convolve(rng.standard_normal(N).astype(np.float32), np.ones(400) / 400, 'same') * 6 * (0.6 + 0.4 * np.sin(tt * 0.7) ** 2)
    root = S.get('drone_hz', 55); drone = 0.5 * np.sin(2 * np.pi * root * tt) + 0.3 * np.sin(2 * np.pi * root * 1.498 * tt) + 0.2 * np.sin(2 * np.pi * root * 2 * tt + np.sin(tt * 0.5))
    k = int(0.3 * SR); cs = np.cumsum(np.concatenate([np.zeros(k // 2 + 1, np.float32), np.abs(voice), np.zeros(k, np.float32)])); env = (cs[k:k + N] - cs[:N]) / k; duck = 1 - np.clip(env * 8, 0, 0.7)   # fast moving average; duck = 1 - np.clip(env * 8, 0, 0.7)
    import sys as _s; _s.path.insert(0, '/home/user/wiki-render-pipeline'); from fyt import music as _m
    mus = _m.compose(total + 1, energetic=True, seed=sum(map(ord, S['project'])), mood=S.get('mood', 'curious')).mean(axis=1)[:N].astype(np.float32)
    mus = np.pad(mus, (0, N - len(mus))); mus /= max(1e-6, np.abs(mus).max())
    mduck = 1 - np.clip(env * 10, 0, 0.55)
    mix = (voice * 0.92 + (wind * S.get('wind', 0.05) + drone * 0.025) * duck + mus * S.get('music', 0.22) * mduck) * np.clip(np.minimum(tt / 0.4, (total - tt) / 0.6), 0, 1)
    mix = np.clip(mix / max(1e-6, np.abs(mix).max()) * 0.89, -1, 1)
    with wave.open(f'{W}/mix.wav', 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype('<i2').tobytes())
    os.makedirs(f'{P}/exports', exist_ok=True)
    out = f"{P}/exports/{S['project']}_9x16_{time.strftime('%Y%m%d')}{'' if use_painted else '_animatic'}.mp4"
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{W}/picture.mp4', '-i', f'{W}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', '-movflags', '+faststart', out], check=True)
    # QC contact sheet: first frame of each shot
    sheet = Image.new('RGB', (270 * len(order), 480), 'white')
    for i, sid in enumerate(order):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(starts[sid] + 0.3), '-i', out, '-frames:v', '1', '-vf', 'scale=270:480', f'{W}/qc_{sid}.png'])
        if os.path.exists(f'{W}/qc_{sid}.png'): sheet.paste(Image.open(f'{W}/qc_{sid}.png'), (270 * i, 0))
    sheet.save(out[:-4] + '_sheet.jpg', quality=88); log('wrote', out, round(total, 2), 's')


{'tts': tts, 'chars': chars, 'gen': gen, 'ops': ops, 'paint': paint, 'final': final, 'animatic': lambda: final(False)}[STEP]()
