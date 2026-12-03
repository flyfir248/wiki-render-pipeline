import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *; from warren2 import bust
from PIL import ImageDraw, ImageFont
ages = ['child', 'teen', 'young', 'middle', 'elder']
cells = [('neutral', None, False), ('smile', None, False), ('focus', None, False), ('surprise', None, False), ('talk', 'A', False), ('neutral', None, True)]
CW, CH = 400, 560; W, H = CW * len(cells) + 220, CH * len(ages) + 200
bg = Layer(W, H, 'bg'); bg.rect(0, 0, W, H, '#EFE2C8', grad=0.05, rough=0)
fg = Layer(W, H, 'fg')
for r, a in enumerate(ages):
    for c, (e, m, fl) in enumerate(cells):
        bust(fg, 220 + CW * c + CW / 2, 120 + CH * r + 220, 300 if a != 'child' else 285, a, expr=e, mouth=m, flip=fl, look=(-1 if fl else 1, 0) if e != 'focus' else (0.5, 0.8), hatch=True)
out = composite([bg, fg], W, H, grain=0.04, vignette=0.05)
im = Image.fromarray((out * 255).astype('uint8')); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 34); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 26)
except Exception: f = f2 = ImageFont.load_default()
d.text((30, 30), 'WARREN BUFFETT - MODEL SHEET v1 (code-painted)', fill=(60, 40, 30), font=f)
for c, (e, m, fl) in enumerate(cells): d.text((220 + CW * c + 120, 80), e + (' (L)' if fl else ''), fill=(90, 70, 55), font=f2)
labels = ['Child 8-12\n1938-42', 'Teen 13-18\n1943-48', 'Young 25-35\n1955-65', 'Middle 45-65\n1975-95', 'Elder 75-96\n2005-26']
for r, l in enumerate(labels): d.multiline_text((24, 120 + CH * r + 200), l, fill=(90, 70, 55), font=f2)
im.save('/home/user/b2d/out/model_sheet_v1.png')
