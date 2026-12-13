"""Split heavy Krita paint programs so Krita never stalls: any <layer>.ops.json with more than MAX ops is cut into
<layer>.ops.json, <layer>_b.ops.json, <layer>_c.ops.json ... painted as separate layers and stacked in the same place.
Run after the shot script has written ops (RUN.md step 1b):  python tools/split_heavy.py proj/shots [MAX]"""
import json, glob, os, sys, copy
root = sys.argv[1]; MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 380
split = {}   # (sid, name) -> [extra names]
for f in sorted(glob.glob(os.path.join(root, 's*', '*.ops.json'))):
    d = json.load(open(f)); ops = d['ops']
    if len(ops) <= MAX or any(o.get('clip') for o in ops): continue
    n = -(-len(ops) // MAX); sz = -(-len(ops) // n); sid = os.path.basename(os.path.dirname(f)); nm = d['name']; extra = []
    for k in range(n):
        part = dict(d, ops=ops[k * sz:(k + 1) * sz])
        if k == 0: json.dump(part, open(f, 'w')); continue
        en = f'{nm}_{"bcdefgh"[k - 1]}'; part['name'] = en; part['objects'] = 0; extra.append(en)
        json.dump(part, open(os.path.join(os.path.dirname(f), f'{en}.ops.json'), 'w'))
    split[(sid, nm)] = extra; print(f'split {sid}/{nm}: {len(ops)} ops -> {n} parts')
for f in sorted(glob.glob(os.path.join(root, 's*', 'shot.json'))):
    m = json.load(open(f)); sid = os.path.basename(os.path.dirname(f)); out = []; changed = False
    for L in m['layers']:
        out.append(L)
        if 'frames' in L: continue
        src = L['src']; owner = sid; base = src
        if src.startswith('../'): owner, base = src.split('/')[1], src.split('/')[2]
        nm = base[:-4]
        for en in split.get((owner, nm), []):
            if any(x.get('src', '').endswith(f'{en}.png') for x in m['layers']): continue
            E = copy.deepcopy(L); E['src'] = src[:-len(base)] + f'{en}.png'; E['objects'] = []; out.append(E); changed = True
    if changed: m['layers'] = out; json.dump(m, open(f, 'w'), indent=1)
