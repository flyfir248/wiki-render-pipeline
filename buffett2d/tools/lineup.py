import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *; from warren import *
W, H = 2400, 1300
bg = Layer(W, H, 'bg'); bg.rect(0, 0, W, H, '#EFE2C8', grad=0.08, mottle=0.04, rough=0)
fg = Layer(W, H, 'fg')
outfits = {
 'child': dict(top='#E9DCC2', pants='#5B4A3A', shorts=True, socks='#CDBEA2', braces='#7A3B2E', shoes='#4A3022'),
 'teen': dict(top='#8A6A44', sleeve='#E5DCC8', pants='#5E5A54', shoes='#E7E1D6'),
 'young': dict(top='#6E6A62', suit=True, tie='#2E3440', pants='#6E6A62', plaid='#9C978C'),
 'middle': dict(top='#5E5A55', suit=True, tie='#7A2E35', pants='#5E5A55'),
 'elder': dict(top='#4E5566', suit=True, tie='#B23A3A', pants='#4E5566'),
}
labels = ['child', 'teen', 'young', 'middle', 'elder']
xs = [260, 700, 1170, 1660, 2140]
groundy = 1180
S = 165
for x, age in zip(xs, labels):
    hr = AGES[age]['head_ratio']
    total = hr * S * (0.78 if age == 'child' else 0.9 if age == 'teen' else 1.0)
    s = total / hr
    if age == 'elder': s *= 0.98
    top = groundy - total + s * 1.0
    fg.ellipse(x, groundy + 8, 150, 18, '#C9B48A', alpha=0.6, grad=0)
    body(fg, x, top, s, age, outfits[age])
    head(fg, x + 0.02 * s, top - s * 0.55, s * 1.05, age, turn=0.3, expr='smile' if age in ('child', 'elder') else 'neutral' if age == 'teen' else 'focus' if age == 'young' else 'smile')
out = composite([bg, fg], W, H, grain=0.05, vignette=0.15)
save(out, '/home/user/b2d/out/lineup.png')
