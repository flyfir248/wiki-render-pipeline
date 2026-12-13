"""Write skin_colors.json: every skin tone used by L2 characters plus the shade/light/mix variants the
drawing code derives from them, so the laptop painter (K2D_SKIN_FILE) treats them as skin."""
import sys, json, re
sys.path.insert(0, '/home/user/wb')
from illus import shade, light, mix
import bust2, crowd2
base = {c['skin'] for c in bust2.CAST.values()} | set(crowd2.SKINS) | {'#D89A74', '#C68A60', '#E4A280'}
out = set()
for c in base:
    out.add(c.upper())
    for k in range(1, 13):
        t = k * 0.05
        out |= {shade(c, t).upper(), light(c, t).upper(), shade(shade(c, t), 0.3).upper()}
    for blush in [x['blush'] for x in bust2.CAST.values()]: out |= {mix(c, blush, t).upper() for t in (0.2, 0.3, 0.4, 0.5)}
json.dump(sorted(out), open(sys.argv[1], 'w'), indent=0); print(len(out), 'skin colours')
