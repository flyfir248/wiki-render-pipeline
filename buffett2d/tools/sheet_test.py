import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *; from warren2 import bust
ages = sys.argv[1].split(',') if len(sys.argv) > 1 else ['child', 'teen', 'young', 'middle', 'elder']
W, H = 760 * len(ages), 1100
bg = Layer(W, H, 'bg'); bg.rect(0, 0, W, H, '#EFE2C8', grad=0.06, rough=0)
fg = Layer(W, H, 'fg')
for i, a in enumerate(ages):
    sz = 430 if a != 'child' else 400
    bust(fg, 380 + i * 760, 380, sz, a, expr=('smile' if a in ('child', 'elder') else 'neutral'))
save(composite([bg, fg], W, H, grain=0.05, vignette=0.1), '/home/user/b2d/out/busts.png')
