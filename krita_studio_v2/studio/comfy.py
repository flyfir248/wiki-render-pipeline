"""Minimal ComfyUI API client for the Krita Shorts studio (TIER-1: SD 1.5, --lowvram, batch 1, char-05).

gen(prompt, out_png, w, h, seed, ref=None, ref_weight=0.7, pose=None, pose_strength=0.85, neg=NEG)
  ref  = path to a locked model-sheet crop (identity/style via IP-Adapter, STANDARD preset)
  pose = path to an OpenPose skeleton PNG (structure via ControlNet openpose)
If ref and pose together run out of VRAM, call with two_pass=True: pass 1 pose only, pass 2 img2img + ref at denoise 0.4.
"""
import json, os, time, uuid, urllib.request, urllib.parse, mimetypes, shutil

HOST = os.environ.get('COMFY_HOST', 'http://127.0.0.1:8188')
CKPT = os.environ.get('COMFY_CKPT', 'dreamshaper_8.safetensors')
CN_POSE = os.environ.get('COMFY_CN_POSE', 'control_v11p_sd15_openpose_fp16.safetensors')
CN_LINE = os.environ.get('COMFY_CN_LINE', 'control_v11p_sd15_lineart_fp16.safetensors')
STYLE = ('editorial gouache illustration for an animated documentary, flat colour shapes with 2-3 values each, '
         'dry brush edges, subtle coloured-pencil hatching in shadows, warm paper grain, clean readable silhouette')
NEG = ('photo, photorealistic, 3d render, cgi, glossy, plastic skin, text, letters, watermark, signature, logo, frame, border, '
       'blurry, lowres, jpeg artifacts, deformed hands, extra fingers, extra limbs, missing limbs, cropped, multiple views')


def _post(path, data, ctype='application/json'):
    req = urllib.request.Request(HOST + path, data=data, headers={'Content-Type': ctype})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())


def _get(path):
    return urllib.request.urlopen(HOST + path, timeout=60).read()


def upload(path):
    name = f'{uuid.uuid4().hex[:8]}_{os.path.basename(path)}'
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f'Content-Type: {mimetypes.guess_type(path)[0] or "image/png"}\r\n\r\n').encode() + open(path, 'rb').read() + \
           f'\r\n--{b}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n--{b}--\r\n'.encode()
    return _post('/upload/image', body, f'multipart/form-data; boundary={b}')['name']


def graph(prompt, neg, w, h, seed, steps=26, cfg=6.5, ref=None, ref_weight=0.7, pose=None, pose_strength=0.85,
          init=None, denoise=1.0, line=None, line_strength=0.7):
    g = {
        '1': {'class_type': 'CheckpointLoaderSimple', 'inputs': {'ckpt_name': CKPT}},
        '2': {'class_type': 'CLIPTextEncode', 'inputs': {'text': prompt, 'clip': ['1', 1]}},
        '3': {'class_type': 'CLIPTextEncode', 'inputs': {'text': neg, 'clip': ['1', 1]}},
        '4': {'class_type': 'EmptyLatentImage', 'inputs': {'width': w, 'height': h, 'batch_size': 1}},
        '6': {'class_type': 'VAEDecode', 'inputs': {'samples': ['5', 0], 'vae': ['1', 2]}},
        '7': {'class_type': 'SaveImage', 'inputs': {'images': ['6', 0], 'filename_prefix': 'kshorts'}},
    }
    model, pos, negc, latent = ['1', 0], ['2', 0], ['3', 0], ['4', 0]
    if init:
        g['30'] = {'class_type': 'LoadImage', 'inputs': {'image': upload(init)}}
        g['31'] = {'class_type': 'VAEEncode', 'inputs': {'pixels': ['30', 0], 'vae': ['1', 2]}}
        latent = ['31', 0]
    if ref:
        g['10'] = {'class_type': 'IPAdapterUnifiedLoader', 'inputs': {'model': ['1', 0], 'preset': 'STANDARD (medium strength)'}}
        g['11'] = {'class_type': 'LoadImage', 'inputs': {'image': upload(ref)}}
        g['12'] = {'class_type': 'IPAdapter', 'inputs': {'model': ['10', 0], 'ipadapter': ['10', 1], 'image': ['11', 0], 'weight': ref_weight,
                                                         'start_at': 0.0, 'end_at': 1.0, 'weight_type': 'standard'}}
        model = ['12', 0]
    for key, img, cn, st in (('20', pose, CN_POSE, pose_strength), ('25', line, CN_LINE, line_strength)):
        if not img: continue
        k1, k2, k3 = key, str(int(key) + 1), str(int(key) + 2)
        g[k1] = {'class_type': 'ControlNetLoader', 'inputs': {'control_net_name': cn}}
        g[k2] = {'class_type': 'LoadImage', 'inputs': {'image': upload(img)}}
        g[k3] = {'class_type': 'ControlNetApplyAdvanced', 'inputs': {'positive': pos, 'negative': negc, 'control_net': [k1, 0], 'image': [k2, 0],
                                                                      'strength': st, 'start_percent': 0.0, 'end_percent': 0.85}}
        pos, negc = [k3, 0], [k3, 1]
    g['5'] = {'class_type': 'KSampler', 'inputs': {'model': model, 'seed': int(seed), 'steps': steps, 'cfg': cfg, 'sampler_name': 'dpmpp_2m',
                                                   'scheduler': 'karras', 'positive': pos, 'negative': negc, 'latent_image': latent, 'denoise': denoise}}
    return g


def run(g, out_png, timeout=900):
    pid = _post('/prompt', json.dumps({'prompt': g, 'client_id': 'kshorts'}).encode())['prompt_id']
    t0 = time.time()
    while time.time() - t0 < timeout:
        h = json.loads(_get(f'/history/{pid}'))
        if pid in h:
            st = h[pid].get('status', {})
            if st.get('status_str') == 'error': raise RuntimeError(json.dumps(st)[:800])
            for node in h[pid]['outputs'].values():
                for im in node.get('images', []):
                    q = urllib.parse.urlencode({'filename': im['filename'], 'subfolder': im['subfolder'], 'type': im['type']})
                    os.makedirs(os.path.dirname(os.path.abspath(out_png)), exist_ok=True)
                    open(out_png, 'wb').write(_get('/view?' + q)); return time.time() - t0
        time.sleep(1.0)
    raise TimeoutError(out_png)


def _fake(out_png, w, h, seed, key):
    import numpy as np
    from PIL import Image, ImageDraw
    r = np.random.default_rng(seed); im = Image.new('RGB', (w, h), (200, 200, 200) if key else tuple(int(v) for v in r.integers(80, 220, 3))); d = ImageDraw.Draw(im)
    for _ in range(14):
        x, y = r.integers(0, w), r.integers(0, h); s = int(r.integers(30, 160)); d.ellipse([x - s, y - s, x + s, y + s], fill=tuple(int(v) for v in r.integers(30, 240, 3)))
    os.makedirs(os.path.dirname(os.path.abspath(out_png)), exist_ok=True); im.save(out_png); return 0.0


def gen(prompt, out_png, w=512, h=768, seed=1, ref=None, ref_weight=0.7, pose=None, pose_strength=0.85, neg=NEG, style=True,
        two_pass=False, line=None, line_strength=0.7, init=None, denoise=1.0, steps=26):
    if os.environ.get('COMFY_FAKE'): return _fake(out_png, w, h, seed, 'plain flat light grey' in prompt)
    full = f'{prompt}, {STYLE}' if style else prompt
    if two_pass and ref and (pose or line):
        tmp = out_png + '.pass1.png'
        run(graph(full, neg, w, h, seed, steps, pose=pose, pose_strength=pose_strength, line=line, line_strength=line_strength), tmp)
        return run(graph(full, neg, w, h, seed, steps, ref=ref, ref_weight=ref_weight, init=tmp, denoise=0.42), out_png)
    return run(graph(full, neg, w, h, seed, steps, ref=ref, ref_weight=ref_weight, pose=pose, pose_strength=pose_strength,
                     line=line, line_strength=line_strength, init=init, denoise=denoise), out_png)
