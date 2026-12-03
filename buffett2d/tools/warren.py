"""Warren Buffett cutout character, five ages, painted with paint.Layer."""
import numpy as np
from paint import hexc

AGES = {
 'child':  dict(skin='#F0B48C', shade='#C9805F', cheek='#E88A6E', hair='#7A4A2A', glasses=False, line='#3B2418', brow='#6A3E22', browW=0.055, head_ratio=5.2, crown=0.0, wrinkle=0, jaw=0.80, nose=0.20, tip=0.040, ear=0.15),
 'teen':   dict(skin='#EDB088', shade='#C47C5C', cheek='#E28A70', hair='#6E4428', glasses=True, gl_style='round', line='#3B2418', brow='#5E3820', browW=0.055, head_ratio=6.0, crown=0.0, wrinkle=0, jaw=0.76, nose=0.24, tip=0.042, ear=0.16),
 'young':  dict(skin='#E8AA82', shade='#BE7658', cheek='#DC8670', hair='#5E3C26', glasses=True, gl_style='horn', line='#2E2420', brow='#4A3022', browW=0.06, head_ratio=6.5, crown=0.0, wrinkle=0, jaw=0.76, nose=0.26, tip=0.045, ear=0.16),
 'middle': dict(skin='#E2A27C', shade='#B46E55', cheek='#D9846E', hair='#9A928A', glasses=True, gl_style='big', line='#2E2420', brow='#6E6660', browW=0.07, head_ratio=6.5, crown=0.3, wrinkle=1, jaw=0.80, nose=0.27, tip=0.052, ear=0.17),
 'elder':  dict(skin='#E3A889', shade='#B87A66', cheek='#DB8C7A', hair='#EDEAE4', glasses=True, gl_style='big', line='#2E2420', brow='#F2EFEA', browW=0.085, head_ratio=6.3, crown=0.6, wrinkle=2, jaw=0.82, nose=0.28, tip=0.06, ear=0.18),
}

def head(L, cx, cy, S, age='young', turn=0.35, expr='smile', look=(0.3, 0.0), blink=0.0, mouth='closed'):
    """S = head height in px (chin to top of hair). turn: 0 front, +1 profile facing screen-right."""
    A = AGES[age]; t = turn
    P = lambda x, y: (cx + x * S, cy + y * S)
    fw = 0.36  # half face width at cheek
    sh = (t * 0.10)  # feature shift toward facing side
    # neck
    L.poly([P(-0.13 + sh * 0.3, 0.25), P(0.12 + sh * 0.3, 0.25), P(0.13 + sh * 0.3, 0.62), P(-0.14 + sh * 0.3, 0.62)], A['shade'], smooth=False, grad=0.1)
    # ears (far ear hidden when turned)
    er = A['ear']
    far_x = -fw - 0.03 + t * 0.12; near_x = fw + 0.02 + t * 0.06
    if t < 0.75:
        L.ellipse(*P(far_x if t >= 0 else -far_x, 0.02), er * 0.42 * S * (1 - t * 0.5), er * 0.62 * S, A['shade'] if t > 0.2 else A['skin'])
    L.ellipse(*P(-(near_x) if t > 0 else near_x, 0.02), er * 0.48 * S, er * 0.66 * S, A['skin'], grad=0.15, light=(1, -1))
    # face
    jaw = A['jaw']
    face = [P(0.00 + sh, -0.44), P(fw * 0.92 + sh * 0.5, -0.30), P(fw + sh * 0.6, -0.02), P(fw * jaw + sh * 0.9, 0.22), P(0.12 + sh * 1.4, 0.38), P(0.0 + sh * 1.3, 0.42),
            P(-0.12 + sh * 0.6, 0.38), P(-fw * jaw + sh * 0.1, 0.22), P(-fw + sh * 0.0, -0.02), P(-fw * 0.92 + sh * 0.0, -0.30)]
    fm = L.poly(face, A['skin'], grad=0.14, light=(0.6, -1), mottle=0.05)
    # shadow side of face (away from light at screen-right top)
    L.poly([P(-fw - 0.01, -0.05), P(-fw * 0.98, -0.28), P(-fw * 0.55, -0.40), P(-fw * 0.72, -0.05), P(-fw * 0.6 + 0.02, 0.24), P(-0.06, 0.39), P(-fw * jaw, 0.23)], A['shade'], alpha=0.55, clip=fm)
    # cheeks
    L.ellipse(*P(0.19 + sh * 1.2, 0.10), 0.08 * S, 0.05 * S, A['cheek'], alpha=0.45, rough=2)
    L.ellipse(*P(-0.17 + sh * 0.7, 0.10), 0.07 * S, 0.045 * S, A['cheek'], alpha=0.35, rough=2)
    L.hatch(fm * (np.ones_like(fm)), A['shade'], angle=75, spacing=9, width=0.9, alpha=0.0)
    # hair
    hc = A['hair']; cr = A['crown']
    hair = [P(-fw - 0.03, -0.06), P(-fw - 0.02, -0.30), P(-0.20, -0.48 + cr * 0.05), P(0.05 + sh, -0.52 + cr * 0.06), P(0.28 + sh, -0.47), P(fw + 0.02 + sh * 0.6, -0.30), P(fw + sh * 0.6, -0.14),
            P(fw - 0.06 + sh * 0.6, -0.24), P(0.12 + sh, -0.33 + cr * 0.04), P(-0.10, -0.32 + cr * 0.03), P(-fw + 0.06, -0.20), P(-fw + 0.03, -0.06)]
    hm = L.poly(hair, hc, grad=0.2, light=(0.5, -1), streak=0.05)
    # combed-back strands
    for k in range(7):
        x0 = -0.26 + k * 0.08 + sh * 0.6
        L.stroke([P(x0, -0.33 + abs(x0) * 0.1), P(x0 - 0.06, -0.44), P(x0 - 0.14, -0.47)], A['line'] if age not in ('elder', 'middle') else '#8C847C', 1.1 * S / 300, alpha=0.5)
    if age == 'child':  # cowlick
        L.stroke([P(-0.05, -0.50), P(-0.02, -0.58), P(0.03, -0.60)], hc, 0.025 * S, 0.006 * S)
    if age == 'elder':  # wispy flyaways
        for k in range(5):
            L.stroke([P(-0.2 + k * 0.1, -0.48), P(-0.24 + k * 0.1, -0.56), P(-0.30 + k * 0.1, -0.57)], hc, 0.006 * S, alpha=0.9)
    # brows
    by = -0.12; bw = A['browW']
    lift = {'smile': 0.0, 'neutral': 0.0, 'surprise': -0.05, 'focus': 0.02}.get(expr, 0)
    for side in (-1, 1):
        x = side * 0.14 + sh * (1.15 if side > 0 else 0.7)
        inner = -0.015 if expr == 'focus' else 0
        L.stroke([P(x - side * 0.08 * (1 - 0.3 * t * (side < 0)), by + lift + 0.01 + inner * (1)), P(x, by + lift - 0.025), P(x + side * 0.08, by + lift - 0.005)], A['brow'], bw * S, bw * S * 0.45)
    # eyes
    ey = -0.035
    for side in (-1, 1):
        x = side * 0.14 + sh * (1.15 if side > 0 else 0.7)
        sx = 0.035 * (1 - 0.35 * t * (side < 0))
        if blink > 0.6:
            L.stroke([P(x - sx, ey), P(x, ey + 0.012), P(x + sx, ey)], A['line'], 0.012 * S)
        else:
            L.ellipse(*P(x, ey), sx * S, 0.026 * S * (1 - blink), '#F4EEE4', rough=0.3, grad=0)
            L.ellipse(*P(x + look[0] * 0.016, ey + look[1] * 0.01), 0.017 * S, 0.020 * S * (1 - blink), '#2A1E18', rough=0.2, grad=0)
            L.ellipse(*P(x + look[0] * 0.016 + 0.006, ey - 0.008), 0.005 * S, 0.005 * S, '#FFFFFF', rough=0, grad=0)
            L.stroke([P(x - sx * 1.2, ey - 0.012), P(x, ey - 0.03), P(x + sx * 1.2, ey - 0.014)], A['line'], 0.011 * S, 0.006 * S)
        if expr == 'smile' or A['wrinkle']:
            L.stroke([P(x + side * 0.05, ey + 0.005), P(x + side * 0.068, ey + 0.02)], A['shade'], 0.006 * S, alpha=0.8)
    # nose
    nx = 0.02 + sh * 1.5; nl = A['nose']
    L.poly([P(nx - 0.02, -0.06), P(nx + 0.025 + t * 0.02, -0.02), P(nx + 0.035 + t * 0.04, nl - 0.12), P(nx - 0.04, nl - 0.10)], A['shade'], alpha=0.45, clip=fm)
    L.ellipse(*P(nx + 0.01 + t * 0.03, nl - 0.10), A['tip'] * S, A['tip'] * 0.8 * S, A['skin'], grad=0.25, light=(1, -1))
    L.stroke([P(nx - 0.03, nl - 0.085), P(nx + 0.005, nl - 0.07), P(nx + 0.04 + t * 0.03, nl - 0.09)], A['shade'], 0.01 * S)
    # glasses
    if A['glasses']:
        gcol = '#2A2420'; st = A.get('gl_style', 'round')
        rx, ry = {'round': (0.075, 0.07), 'horn': (0.085, 0.065), 'big': (0.10, 0.085)}[st]
        wline = {'round': 0.008, 'horn': 0.016, 'big': 0.013}[st]
        for side in (-1, 1):
            x = side * 0.145 + sh * (1.15 if side > 0 else 0.7)
            rxs = rx * (1 - 0.35 * t * (side < 0))
            ang = np.linspace(0, 2 * np.pi, 24, endpoint=False)
            pts = [P(x + rxs * np.cos(a) * (1.0 + 0.08 * np.cos(4 * a)), ey + 0.005 + ry * np.sin(a)) for a in ang]
            L.ellipse(*P(x, ey + 0.005), rxs * S, ry * S, '#FFF6E6', alpha=0.18, rough=0, grad=0)
            L.stroke(pts + [pts[0]], gcol, wline * S, smooth=False, rough=0.2)
        L.stroke([P(-0.07 + sh * 0.7, ey - 0.005), P(0.0 + sh, ey - 0.02), P(0.07 + sh * 1.15, ey - 0.005)], gcol, wline * S * 0.8)
        L.stroke([P(fw * 0.96 + sh * 0.6, ey), P(fw + 0.02 + sh * 0.6, ey - 0.01)], gcol, wline * S)
    # mouth
    my = 0.245
    mx = 0.03 + sh * 1.3
    if mouth == 'open' or expr == 'surprise':
        L.ellipse(*P(mx, my + 0.01), 0.05 * S, 0.04 * S, '#7A2E28', rough=0.3, grad=0)
        L.ellipse(*P(mx, my - 0.012), 0.04 * S, 0.010 * S, '#F4EEE4', rough=0.2, grad=0)
    elif expr == 'smile':
        L.poly([P(mx - 0.11, my - 0.02), P(mx, my + 0.035), P(mx + 0.12, my - 0.04), P(mx, my + 0.01)], '#8A3A30', smooth=True, rough=0.3, grad=0)
        L.stroke([P(mx - 0.12, my - 0.025), P(mx, my + 0.03), P(mx + 0.13, my - 0.045)], A['line'], 0.012 * S, 0.008 * S)
        L.stroke([P(mx + 0.13, my - 0.06), P(mx + 0.145, my - 0.03)], A['shade'], 0.008 * S)
    else:
        L.stroke([P(mx - 0.09, my), P(mx, my + 0.005 if expr != 'focus' else my - 0.005), P(mx + 0.09, my - 0.01)], A['line'], 0.011 * S, 0.007 * S)
    if A['wrinkle']:
        for k in range(A['wrinkle'] + 1):
            L.stroke([P(-0.12 + sh, -0.24 - k * 0.035), P(0.0 + sh, -0.255 - k * 0.035), P(0.12 + sh, -0.24 - k * 0.035)], A['shade'], 0.005 * S, alpha=0.6)
        L.stroke([P(mx - 0.11, 0.10), P(mx - 0.13, 0.17), P(mx - 0.12, 0.23)], A['shade'], 0.008 * S, alpha=0.7)
        L.stroke([P(mx + 0.13, 0.09), P(mx + 0.15, 0.16), P(mx + 0.14, 0.22)], A['shade'], 0.008 * S, alpha=0.7)
    return fm

def body(L, cx, top, S, age, outfit, pose='stand', arm='down'):
    """cx = centre x, top = y of shoulders, S = head height. Draws torso, arms, legs. Returns hand positions."""
    A = AGES[age]; P = lambda x, y: (cx + x * S, top + y * S)
    total = A['head_ratio'] * S
    leg_len = total * 0.47 / S
    torso_len = total * 0.30 / S
    sw = {'child': 0.42, 'teen': 0.50, 'young': 0.60, 'middle': 0.66, 'elder': 0.60}[age]
    o = outfit
    # legs
    hip = torso_len
    if pose != 'sit':
        for side, ph in ((-1, 0), (1, 0)):
            lx = side * sw * 0.32
            if o.get('shorts'):
                L.poly([P(lx - 0.13, hip - 0.05), P(lx + 0.13, hip - 0.05), P(lx + 0.14, hip + leg_len * 0.42), P(lx - 0.14, hip + leg_len * 0.42)], o['pants'], smooth=False, grad=0.15)
                L.poly([P(lx - 0.07, hip + leg_len * 0.42), P(lx + 0.07, hip + leg_len * 0.42), P(lx + 0.065, hip + leg_len * 0.62), P(lx - 0.065, hip + leg_len * 0.62)], A['skin'], smooth=False)
                L.poly([P(lx - 0.075, hip + leg_len * 0.62), P(lx + 0.075, hip + leg_len * 0.62), P(lx + 0.07, hip + leg_len * 0.95), P(lx - 0.07, hip + leg_len * 0.95)], o.get('socks', '#D8CCB4'), smooth=False)
            else:
                L.poly([P(lx - 0.15, hip - 0.05), P(lx + 0.15, hip - 0.05), P(lx + 0.12, hip + leg_len * 0.95), P(lx - 0.12, hip + leg_len * 0.95)], o['pants'], smooth=False, grad=0.15, streak=0.06)
            L.poly([P(lx - 0.10, hip + leg_len * 0.93), P(lx + 0.10 + 0.12 * (side > 0), hip + leg_len * 0.93), P(lx + 0.16 + 0.10 * (side > 0), hip + leg_len + 0.03), P(lx - 0.11, hip + leg_len + 0.03)], o.get('shoes', '#3A2A20'), grad=0.25)
    # torso
    torso = [P(-sw, 0.04), P(0, -0.04), P(sw, 0.04), P(sw * 0.92, torso_len * 0.6), P(sw * 0.78, hip + 0.04), P(-sw * 0.78, hip + 0.04), P(-sw * 0.92, torso_len * 0.6)]
    tm = L.poly(torso, o['top'], grad=0.18, light=(0.6, -1), streak=0.05)
    if o.get('plaid'):
        L.hatch(tm, o['plaid'], angle=90, spacing=14, width=1.1, alpha=0.45)
        L.hatch(tm, o['plaid'], angle=0, spacing=14, width=1.1, alpha=0.35)
    L.hatch(tm * (np.linspace(1, 0, L.W)[None, :] > 0), A['line'], angle=65, spacing=8, width=0.9, alpha=0.18)
    if o.get('suit'):
        # shirt + tie V
        L.poly([P(-0.14, -0.02), P(0.14, -0.02), P(0.0, torso_len * 0.55)], o.get('shirt', '#F1EADC'), smooth=False, grad=0)
        L.poly([P(-0.035, 0.0), P(0.035, 0.0), P(0.05, torso_len * 0.5), P(0.0, torso_len * 0.58), P(-0.05, torso_len * 0.5)], o.get('tie', '#2E3440'), smooth=False)
        L.stroke([P(-0.15, -0.02), P(-0.05, torso_len * 0.45), P(0.0, torso_len * 0.62)], A['line'], 0.012 * S, alpha=0.8)
        L.stroke([P(0.15, -0.02), P(0.05, torso_len * 0.45), P(0.0, torso_len * 0.62)], A['line'], 0.012 * S, alpha=0.8)
    if o.get('braces'):
        for side in (-1, 1):
            L.stroke([P(side * 0.22, 0.0), P(side * 0.2, hip)], o['braces'], 0.035 * S)
    # arms
    hands = {}
    for side in (-1, 1):
        sx = side * sw * 0.95
        if arm == 'hold' and side == 1:
            elbow, hand = P(sx + 0.05, torso_len * 0.55), P(sx - 0.25, torso_len * 0.55 + 0.05)
        elif arm == 'hold' and side == -1:
            elbow, hand = P(sx - 0.02, torso_len * 0.55), P(sx + 0.15, torso_len * 0.62)
        else:
            elbow, hand = P(sx + side * 0.06, torso_len * 0.55), P(sx + side * 0.05, hip + 0.05)
        L.stroke([P(sx, 0.08), elbow, hand], o['sleeve'] if 'sleeve' in o else o['top'], 0.17 * S, 0.14 * S, smooth=False)
        L.ellipse(hand[0], hand[1], 0.075 * S, 0.085 * S, A['skin'], grad=0.2, light=(1, -1))
        hands[side] = hand
    return hands, total
