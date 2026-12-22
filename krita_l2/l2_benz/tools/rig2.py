"""Level-2 posable full-body figure: bust2.portrait head + shoulders on a jointed body drawn with figure2.tube limbs.

    figure(L, x, base, h, who, pose='stand', facing=1, expr='neutral', look=None, hold=None, rng=None, blink=0.0, mouth=None)

x, base = point between the feet on the ground (seated: the seat front edge). h = standing height in px (about 7.4 heads).
Angles in POSES are degrees from straight down, positive = toward the facing direction.
Outfits come from OUTFIT[who]; heads and shirts come from bust2.CAST[who] so close-ups and full figures match.
view 'back' draws the back of the head and hat instead of the face (for walking away / stepping into a door).
"""
import numpy as np
from illus import shade, light, ell_pts, outline, INK
from figure2 import tube, hand
from bust2 import portrait, CAST

LT = (0.6, -0.8)
OUTFIT = {
    'opalminer': dict(shirt='#6E8EAE', sleeve='rolled', legs='shorts', pants='#B8A27A', boot='#6A4A30', sock='#D8D0C0', belt='#4A3220'),
    'tilly': dict(shirt='#F4A0B8', sleeve='short', legs='shorts', pants='#3A6AA8', boot='#E8E0D0', sock=None, belt=None, child=True, sandal=True),
    'tilly_school': dict(shirt='#2A3A6A', sleeve='long', legs='skirt', pants='#4A4A58', boot='#1E1E24', sock='#F4F4F0', belt=None, child=True),
    'tilly_mum': dict(shirt='#3AA0B8', sleeve='short', legs='shorts', pants='#F0E8D8', boot='#C8A070', sock=None, belt=None, sandal=True),
    'tilly_dad': dict(shirt='#E8E0C8', sleeve='short', legs='shorts', pants='#5A6A4A', boot='#8A6A48', sock=None, belt='#4A3220', sandal=True),
    'hotel_staff': dict(shirt='#2E6A5A', sleeve='short', legs='trousers', pants='#2A2A30', boot='#1A1A1A', sock=None, belt='#1A1A1A'),
    'farmer1945': dict(shirt='#C9A27A', sleeve='rolled', legs='trousers', pants='#3A5A8A', boot='#4A3424', sock=None, belt=None, braces='#2E4A78'),
    'clara1945': dict(shirt='#7AA0C8', sleeve='short', legs='skirt', pants='#7AA0C8', boot='#5A3A2A', sock=None, belt=None),
    'lustig': dict(shirt='#2A2C38', sleeve='long', legs='trousers', pants='#2A2C38', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#7A2A3A', dust=False),
    'lustig_bare': dict(shirt='#2A2C38', sleeve='long', legs='trousers', pants='#2A2C38', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#7A2A3A', dust=False),
    'poisson': dict(shirt='#5A4A3A', sleeve='long', legs='trousers', pants='#5A4A3A', boot='#3A2A1E', sock=None, belt=None, suit=True, tie='#2E4A3A', dust=False, stout=True),
    'dealer1': dict(shirt='#3A4A3A', sleeve='long', legs='trousers', pants='#3A4A3A', boot='#2A1E16', sock=None, belt=None, suit=True, tie='#5A2A2A', dust=False),
    'dealer2': dict(shirt='#4A4440', sleeve='long', legs='trousers', pants='#4A4440', boot='#2A1E16', sock=None, belt=None, suit=True, tie='#2A3A5A', dust=False),
    'gendarme': dict(shirt='#1E2A4A', sleeve='long', legs='trousers', pants='#1E2A4A', boot='#121214', sock=None, belt='#1A1A1A', suit=True, tie=None, dust=False, tunic=True),
    'sina': dict(shirt='#2E8A8A', sleeve='short', legs='skirt', pants='#2E8A8A', boot='#3A2A1E', sock=None, belt=None, long_skirt=True, sandal=True, dust=False, print=('#F4F0E8', '#1E5A4A')),
    'tavita': dict(shirt='#C9502C', sleeve='short', legs='skirt', pants='#2A3A5A', boot='#3A2A1E', sock=None, belt=None, long_skirt=True, sandal=True, dust=False, print=('#F2E2A0', '#2E4A3A')),
    'losa': dict(shirt='#F2D060', sleeve='short', legs='skirt', pants='#3AA0B8', boot='#3A2A1E', sock=None, belt=None, child=True, sandal=True, dust=False),
    'matai1892': dict(shirt='#F2EEE4', sleeve='long', legs='skirt', pants='#8A3A2A', boot='#5A3A2A', sock=None, belt=None, long_skirt=True, sandal=True, dust=False),
    'annie': dict(shirt='#E8E2D4', sleeve='long', legs='skirt', pants='#3A3A48', boot='#2A1E18', sock=None, belt=None, long_skirt=True, dust=False, shawl='#5A6A8A'),
    'annie_old': dict(shirt='#E8E2D4', sleeve='long', legs='skirt', pants='#4A3A3A', boot='#2A1E18', sock=None, belt=None, long_skirt=True, dust=False, shawl='#6A3A3A', apron='#F2EEE4'),
    'anthony': dict(shirt='#E8DCC4', sleeve='long', legs='trousers', pants='#5A4A3A', boot='#2A1E18', sock=None, belt=None, braces='#4A3A2A', dust=False, child=True),
    'philip': dict(shirt='#D8D0BC', sleeve='long', legs='shorts', pants='#4A4A50', boot='#2A1E18', sock='#5A5A60', belt=None, braces='#3A4A5A', dust=False, child=True),
    'inspector': dict(shirt='#1E2440', sleeve='long', legs='trousers', pants='#1E2440', boot='#121214', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'researcher': dict(shirt='#7A4A6A', sleeve='long', legs='trousers', pants='#3A4A6A', boot='#3A2A22', sock=None, belt=None, dust=False),
    'annie_girl': dict(shirt='#E8E2D4', sleeve='long', legs='skirt', pants='#6A4A3A', boot='#2A1E18', sock='#3A3A40', belt=None, child=True, dust=False, shawl='#8A6A4A'),
    'prof1927': dict(shirt='#4A3E34', sleeve='long', legs='trousers', pants='#4A3E34', boot='#2A1E18', sock=None, belt=None, suit=True, tie='#7A2E2A', dust=False),
    'custodian': dict(shirt='#D8DEE4', sleeve='long', legs='trousers', pants='#5A5A60', boot='#3A2A22', sock=None, belt=None, braces='#5A4A3A', dust=False),
    'student': dict(shirt='#3A6A9A', sleeve='long', legs='trousers', pants='#3A4A6A', boot='#E8E4DA', sock=None, belt=None, dust=False),
    'sarah': dict(shirt='#1E1C22', sleeve='long', legs='skirt', pants='#1E1C22', boot='#121214', sock=None, belt=None, long_skirt=True, dust=False, shawl='#2E2A34'),
    'sarah_old': dict(shirt='#1E1C22', sleeve='long', legs='skirt', pants='#1E1C22', boot='#121214', sock=None, belt=None, long_skirt=True, dust=False, shawl='#3A3640'),
    'carpenter': dict(shirt='#C8B898', sleeve='rolled', legs='trousers', pants='#4A4A5A', boot='#3A2A1E', sock=None, belt=None, braces='#5A3A24', dust=False, apron='#C8A878'),
    'bia': dict(shirt='#C8B488', sleeve='rolled', legs='trousers', pants='#5A5A3E', boot='#4A3424', sock=None, belt='#3A2A1E', dust=False),
    'sailor': dict(shirt='#F4F2EC', sleeve='short', legs='trousers', pants='#F4F2EC', boot='#121214', sock=None, belt='#1E2A4A', dust=False, sailor=True),
    'keeper1920': dict(shirt='#2A3450', sleeve='long', legs='trousers', pants='#2A3450', boot='#1A1410', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'ironworker': dict(shirt='#5A6A8A', sleeve='rolled', legs='trousers', pants='#3A3A44', boot='#2A1E18', sock=None, belt='#2A1E18', dust=False, hat_kind='hardhat'),
    'wegener': dict(shirt='#2E3440', sleeve='long', legs='trousers', pants='#2E3440', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#5A2A2A', dust=False),
    'wegener_ice': dict(shirt='#4A5A6A', sleeve='long', legs='trousers', pants='#3A3A44', boot='#E8DCC4', sock=None, belt='#2A1E18', dust=False),
    'critic1': dict(shirt='#2A2A30', sleeve='long', legs='trousers', pants='#2A2A30', boot='#121214', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'critic2': dict(shirt='#3A3430', sleeve='long', legs='trousers', pants='#3A3430', boot='#1A1410', sock=None, belt=None, suit=True, tie='#2A3A5A', dust=False, stout=True),
    'galileo': dict(shirt='#1A1614', sleeve='long', legs='skirt', pants='#1A1614', boot='#1A1410', sock=None, belt=None, long_skirt=True, dust=False, shawl='#3A2A22'),
    'louis_lumiere': dict(shirt='#2A2C38', sleeve='long', legs='trousers', pants='#2A2C38', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'parisienne': dict(shirt='#6A2E4A', sleeve='long', legs='skirt', pants='#6A2E4A', boot='#121214', sock=None, belt=None, long_skirt=True, dust=False, shawl='#3A2A3A'),
    'boulevardier': dict(shirt='#3A3430', sleeve='long', legs='trousers', pants='#3A3430', boot='#1A1410', sock=None, belt=None, suit=True, tie='#5A2A2A', dust=False),
    'jackson': dict(shirt='#1A1A20', sleeve='long', legs='trousers', pants='#1A1A20', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'clerk1835': dict(shirt='#5A4030', sleeve='long', legs='trousers', pants='#8A7A5A', boot='#2A1E16', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'merchant1837': dict(shirt='#2A3A2E', sleeve='long', legs='trousers', pants='#6A5A4A', boot='#2A1E16', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'blanchard': dict(shirt='#2A3A6A', sleeve='long', legs='trousers', pants='#E8D8B0', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'washington': dict(shirt='#1E1A1A', sleeve='long', legs='trousers', pants='#1E1A1A', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'jefferson': dict(shirt='#5A4A3A', sleeve='long', legs='trousers', pants='#C8A878', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'adams': dict(shirt='#3A3A2E', sleeve='long', legs='trousers', pants='#3A3A2E', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'madison': dict(shirt='#2A2A30', sleeve='long', legs='trousers', pants='#2A2A30', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'monroe': dict(shirt='#3A2A2A', sleeve='long', legs='trousers', pants='#C8B48A', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'philly1793': dict(shirt='#4A6A8A', sleeve='long', legs='skirt', pants='#4A6A8A', boot='#2A1E16', sock=None, belt=None, long_skirt=True, dust=False, shawl='#E8E0D0'),
    'navvy': dict(shirt='#E8DCC0', sleeve='rolled', legs='trousers', pants='#6A5A44', boot='#2A1E16', sock=None, belt=None, braces='#5A3A22', dust=True, hat_kind='flatcap'),
    'gent1863': dict(shirt='#2A2C38', sleeve='long', legs='trousers', pants='#5A5048', boot='#121214', sock=None, belt=None, suit=True, tie='#7A2A2A', dust=False),
    'lady1863': dict(shirt='#2E5A4A', sleeve='long', legs='skirt', pants='#2E5A4A', boot='#121214', sock=None, belt=None, long_skirt=True, dust=False, shawl='#6A4A3A'),
    'leonard': dict(shirt='#D8E0E8', sleeve='long', legs='trousers', pants='#D8E0E8', boot='#E8E0D0', sock=None, belt=None, dust=False, child=True),
    'bedford': dict(shirt='#4A4E58', sleeve='long', legs='trousers', pants='#4A4E58', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'cryotech': dict(shirt='#F4F6F8', sleeve='long', legs='trousers', pants='#4A4E58', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'driver1970': dict(shirt='#6A8AA8', sleeve='rolled', legs='trousers', pants='#3A4A6A', boot='#5A3E2A', sock=None, belt='#3A2A1E', dust=False),
    'alcortech': dict(shirt='#3A8A9A', sleeve='short', legs='trousers', pants='#3A8A9A', boot='#E8E8E4', sock=None, belt=None, dust=False),
    'deforest': dict(shirt='#2A2C38', sleeve='long', legs='trousers', pants='#2A2C38', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'caruso': dict(shirt='#16161C', sleeve='long', legs='trousers', pants='#16161C', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'soprano1910': dict(shirt='#8A1A24', sleeve='long', legs='skirt', pants='#8A1A24', boot='#1A1A1E', sock=None, belt=None, long_skirt=True, dust=False),
    'operator1910': dict(shirt='#F4F2EC', sleeve='rolled', legs='trousers', pants='#2A3A5A', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'gent1759': dict(shirt='#3A4A6A', sleeve='long', legs='trousers', pants='#C8A878', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'librarian1759': dict(shirt='#1E1A1A', sleeve='long', legs='trousers', pants='#1E1A1A', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'lady1759': dict(shirt='#4A7A8A', sleeve='long', legs='skirt', pants='#4A7A8A', boot='#1A1A1E', sock=None, belt=None, long_skirt=True, dust=False),
    'visitor_now': dict(shirt='#C9502C', sleeve='short', legs='trousers', pants='#3A4A6A', boot='#F4F0E8', sock=None, belt=None, dust=False),
    'senator1919': dict(shirt='#2A2C38', sleeve='long', legs='trousers', pants='#2A2C38', boot='#121214', sock=None, belt=None, suit=True, tie='#8A2A2A', dust=False),
    'agent1920': dict(shirt='#3A3A44', sleeve='long', legs='trousers', pants='#3A3A44', boot='#121214', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'wctu1919': dict(shirt='#2A2630', sleeve='long', legs='skirt', pants='#2A2630', boot='#1A1A1E', sock=None, belt=None, long_skirt=True, dust=False),
    'flapper': dict(shirt='#C8A040', sleeve='short', legs='skirt', pants='#C8A040', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'celebrant1933': dict(shirt='#4A4440', sleeve='long', legs='trousers', pants='#4A4440', boot='#121214', sock=None, belt=None, suit=True, tie='#8A2A2A', dust=False),
    'bartender1920': dict(shirt='#F4F2EC', sleeve='rolled', legs='trousers', pants='#2A2A30', boot='#121214', sock=None, belt=None, dust=False),
    'cook': dict(shirt='#1E2A4A', sleeve='long', legs='trousers', pants='#E8DCC0', boot='#121214', sock=None, belt=None, suit=True, tie='#F4F0E6', dust=False),
    'sailor1773': dict(shirt='#3A4A5A', sleeve='long', legs='trousers', pants='#C8B898', boot='#2A1E16', sock=None, belt=None, dust=False),
    'ely': dict(shirt='#6A4428', sleeve='long', legs='trousers', pants='#3A3A44', boot='#2A1E16', sock=None, belt=None, dust=False),
    'pond': dict(shirt='#1E2A4A', sleeve='long', legs='trousers', pants='#1E2A4A', boot='#121214', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'arnold': dict(shirt='#3A3028', sleeve='long', legs='trousers', pants='#3A3028', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#5A2A2A', dust=False, hat_kind='bowler'),
    'constable1896': dict(shirt='#1A1E2E', sleeve='long', legs='trousers', pants='#1A1E2E', boot='#121214', sock=None, belt='#121214', suit=True, tie=None, dust=False, hat_kind='helmet1896'),
    'flagman': dict(shirt='#6A5A44', sleeve='long', legs='trousers', pants='#4A4038', boot='#2A1E16', sock=None, belt=None, braces='#3A2A1E', dust=False, hat_kind='flatcap'),
    'villager1896': dict(shirt='#5A3A4A', sleeve='long', legs='skirt', long_skirt=True, pants='#3A2E3A', boot='#1A1A1E', sock=None, belt=None, apron='#E8E0D0', dust=False),
    'magistrate1896': dict(shirt='#1A1A1E', sleeve='long', legs='trousers', pants='#1A1A1E', boot='#121214', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'druggist1943': dict(shirt='#3A3A44', sleeve='long', legs='trousers', pants='#3A3A44', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#5A2A2A', dust=False, hat_kind='fedora'),
    'piccard': dict(shirt='#3A4A5A', sleeve='long', legs='trousers', pants='#3A3A44', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'marshall1848': dict(shirt='#6A5A44', sleeve='rolled', legs='trousers', pants='#4A4038', boot='#2A1E16', sock=None, belt=None, braces='#3A2A1E', dust=True, hat_kind='campaign'),
    'miner1849': dict(shirt='#C9302C', sleeve='rolled', legs='trousers', pants='#3A4A6A', boot='#2A1E16', sock=None, belt=None, braces='#3A2A1E', dust=True, hat_kind='flatcap'),
    'bell1915': dict(shirt='#2A2A30', sleeve='long', legs='trousers', pants='#2A2A30', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#1A1A1E', dust=False),
    'watson1915': dict(shirt='#4A4038', sleeve='long', legs='trousers', pants='#4A4038', boot='#1A1A1E', sock=None, belt=None, suit=True, tie='#5A2A2A', dust=False),
    'lineman1914': dict(shirt='#3A4A6A', sleeve='rolled', legs='trousers', pants='#3A3A44', boot='#2A1E16', sock=None, belt='#2A1E16', dust=False, hat_kind='flatcap'),
    'banting': dict(shirt='#F4F6F8', sleeve='long', legs='trousers', pants='#3A3A44', boot='#1A1A1E', sock=None, belt=None, dust=False),
    'best': dict(shirt='#F4F6F8', sleeve='rolled', legs='trousers', pants='#5A5048', boot='#2A1E16', sock=None, belt=None, dust=False),
    'nurse1922': dict(shirt='#F4F6F8', sleeve='long', legs='skirt', pants='#F4F6F8', boot='#E8E8E4', sock=None, belt=None, long_skirt=True, dust=False),
    'painter1937': dict(shirt='#E8E0D0', sleeve='rolled', legs='trousers', pants='#E8E0D0', boot='#3A2A1E', sock=None, belt=None, braces='#C8582A', dust=False),
    'sakha': dict(shirt='#2E3A5A', sleeve='long', legs='skirt', pants='#2E3A5A', boot='#E8DCC4', sock=None, belt='#C9302C', long_skirt=True, dust=False, shawl='#6A5442'),
    'sakha_summer': dict(shirt='#E8DCC0', sleeve='rolled', legs='trousers', pants='#3A4A6A', boot='#5A3A2A', sock=None, belt=None, dust=False),
    'sakha_kid': dict(shirt='#C9302C', sleeve='long', legs='trousers', pants='#2E3440', boot='#E8DCC4', sock=None, belt=None, child=True, dust=False),
    'sakha_kid2': dict(shirt='#2E6AB0', sleeve='long', legs='trousers', pants='#2E3440', boot='#8A6A4A', sock=None, belt=None, child=True, dust=False),
    'sakha_kid3': dict(shirt='#E8B83A', sleeve='long', legs='trousers', pants='#3A3440', boot='#E8DCC4', sock=None, belt=None, child=True, dust=False),
    'opalboy': dict(shirt='#EDE2C8', sleeve='long', legs='trousers', pants='#6A5038', boot='#3A2A1E', sock=None, belt=None, braces='#5A3A24'),
}
POSES = {
    #            torso lean, near/far thigh, near/far shin, near/far upper arm, near/far forearm, hip drop (heads)
    'stand':   dict(lean=0, nt=4, ft=-4, ns=0, fs=-2, nu=-8, fu=8, nf=4, ff=14, drop=0),
    'stand_34': dict(lean=-2, nt=6, ft=-6, ns=2, fs=-4, nu=-4, fu=10, nf=70, ff=16, drop=0),            # near hand up holding a mug
    'walk_a':  dict(lean=5, nt=26, ft=-20, ns=-6, fs=-40, nu=-24, fu=22, nf=-10, ff=40, drop=0.08),
    'walk_b':  dict(lean=5, nt=-18, ft=24, ns=-38, fs=-4, nu=22, fu=-22, nf=40, ff=-8, drop=0.08),
    'step':    dict(lean=8, nt=30, ft=-12, ns=10, fs=-30, nu=-10, fu=14, nf=30, ff=20, drop=0.15),
    'shade':   dict(lean=-3, nt=6, ft=-5, ns=2, fs=-3, nu=135, fu=6, nf=250, ff=14, drop=0),               # near hand flat over the eyes
    'point':   dict(lean=-2, nt=5, ft=-5, ns=0, fs=-3, nu=95, fu=8, nf=92, ff=14, drop=0),
    'kneel':   dict(lean=22, nt=85, ft=-10, ns=0, fs=-95, nu=40, fu=-5, nf=75, ff=20, drop=1.75),         # near knee up, far knee on the ground, near hand brushing the dirt
    'kneel_lift': dict(lean=12, nt=85, ft=-10, ns=0, fs=-95, nu=70, fu=10, nf=150, ff=30, drop=1.75),    # holding something up to the eye
    'sit':     dict(lean=-12, nt=88, ft=84, ns=4, fs=-2, nu=30, fu=24, nf=95, ff=88, drop=1.9, seat=True),  # seated, both hands up holding a paper
    'golf_address': dict(lean=30, nt=12, ft=-12, ns=4, fs=-6, nu=-6, fu=8, nf=4, ff=-4, drop=0.3, club=(0.45, 1.0)),
    'golf_top':     dict(lean=22, nt=10, ft=-16, ns=6, fs=-8, nu=-140, fu=-115, nf=-175, ff=-160, drop=0.25, club=(-1.0, 0.25)),
    'golf_follow':  dict(lean=-8, nt=-6, ft=20, ns=-10, fs=-60, nu=140, fu=118, nf=172, ff=160, drop=0.05, club=(-1.0, 0.5)),
    'carry':   dict(lean=4, nt=20, ft=-16, ns=-4, fs=-30, nu=18, fu=-18, nf=30, ff=20, drop=0.06),         # walking, near hand forward holding a lantern
    'raise':   dict(lean=-6, nt=6, ft=-6, ns=0, fs=-3, nu=160, fu=10, nf=175, ff=20, drop=0),               # near arm raised high (hammer up)
    'strike':  dict(lean=14, nt=10, ft=-8, ns=2, fs=-6, nu=60, fu=10, nf=40, ff=20, drop=0.1),             # hammer brought down
    'pour':    dict(lean=8, nt=6, ft=-6, ns=2, fs=-4, nu=50, fu=40, nf=80, ff=70, drop=0.05),              # both hands forward tipping a pot
    'climb':   dict(lean=10, nt=8, ft=-4, ns=-12, fs=-4, nu=10, fu=8, nf=30, ff=16, drop=0.05),              # one small step up, cane forward
    'binos':   dict(lean=-2, nt=5, ft=-5, ns=0, fs=-3, nu=50, fu=44, nf=200, ff=196, drop=0),               # binoculars raised to the eyes
    'hook':    dict(lean=4, nt=10, ft=-8, ns=2, fs=-6, nu=22, fu=10, nf=40, ff=20, drop=0.05),             # snake hook held low and forward
    'row':     dict(lean=18, nt=80, ft=76, ns=10, fs=6, nu=70, fu=64, nf=80, ff=76, drop=1.9, seat=True),
}


def _rot(v, deg, f):
    a = np.radians(deg) * f
    return np.array([v[0] * np.cos(a) - v[1] * np.sin(a) * 0 + np.sin(a) * v[1] * 0, 0]) if False else np.array([np.sin(a), np.cos(a)])


def _dir(deg, f):   # unit vector: 0 = straight down, positive swings toward facing
    a = np.radians(deg); return np.array([np.sin(a) * f, np.cos(a)])


def joints(x, base, u, P, f, k=1.0):
    hip = np.array([x, base - u * k * (3.9 - P.get('drop', 0))])
    J = {'hip': hip}
    up = -_dir(P['lean'], f) * np.array([1, 1]); up = np.array([np.sin(np.radians(P['lean'])) * f, -np.cos(np.radians(P['lean']))])
    J['neck'] = hip + up * u * 2.75 * k; J['head'] = J['neck'] + up * u * 0.95
    side = np.array([-up[1], up[0]]) * f   # toward the facing direction, perpendicular to the spine
    for s, o in (('n', 0.22), ('f', -0.22)):
        hp = hip + side * o * u * 0.6; J[s + 'hip'] = hp
        kn = hp + _dir(P[s + 't'], f) * u * 1.95 * k; J[s + 'knee'] = kn
        J[s + 'ank'] = kn + _dir(P[s + 's'], f) * u * 1.9 * k
        sh = J['neck'] - up * u * 0.12 + side * (0.62 if s == 'n' else -0.5) * u * (0.8 if k < 1 else 1); J[s + 'sh'] = sh
        e = sh + _dir(P[s + 'u'], f) * u * 1.4 * k; J[s + 'el'] = e
        J[s + 'wr'] = e + _dir(P[s + 'f'], f) * u * 1.25 * k
    return J, up, side


def _boot(L, a, f, u, col, outfit):
    toe = 0.55 * f
    pts = [(a[0] - 0.25 * u * f, a[1] - 0.32 * u), (a[0] + 0.2 * u * f, a[1] - 0.32 * u), (a[0] + 0.28 * u * f, a[1] - 0.05 * u), (a[0] + toe * u, a[1] + 0.02 * u),
           (a[0] + (toe + 0.05) * u, a[1] + 0.16 * u), (a[0] - 0.28 * u * f, a[1] + 0.16 * u)]
    L.poly(pts, col, grad=0.35, light=LT); outline(L, pts, max(1, u * 0.025), alpha=0.6)
    L.stroke([(a[0] - 0.3 * u * f, a[1] + 0.15 * u), (a[0] + (toe + 0.05) * u, a[1] + 0.15 * u)], '#1E1814', u * 0.06)   # sole
    L.stroke([(a[0] - 0.05 * u * f, a[1] - 0.25 * u), (a[0] + 0.25 * u * f, a[1] - 0.02 * u)], light(col, 0.3), u * 0.03, alpha=0.6)   # elastic side / scuff
    L.poly(ell_pts(a[0] + 0.15 * u * f, a[1] - 0.05 * u, 0.2 * u, 0.06 * u, 0, 10), '#C89A6A', alpha=0.35)   # red dust


def _leg(L, J, s, f, u, O):
    hp, k, a = J[s + 'hip'], J[s + 'knee'], J[s + 'ank']
    far = s == 'f'; pc = shade(O['pants'], 0.18) if far else O['pants']
    if O['legs'] == 'skirt':
        sk = shade(CAST_SK(O), 0.15) if far else CAST_SK(O)
        tube(L, hp, k, 0.6 * u, 0.42 * u, sk, bulge=0.05); tube(L, k, a, 0.42 * u, 0.28 * u, sk, bulge=0.2)
        if O.get('sock'): tube(L, a + (k - a) * 0.75, a, 0.34 * u, 0.3 * u, O['sock'], bulge=0, line=False)
    elif O['legs'] == 'shorts':
        mid = hp + (k - hp) * (0.5 if O.get('sandal') else 0.78)
        tube(L, hp, mid, 0.95 * u, 0.78 * u, pc, bulge=0.05)
        sk = shade(CAST_SK(O), 0.15) if far else CAST_SK(O)
        tube(L, mid, k, 0.52 * u, 0.42 * u, sk, bulge=0.05); tube(L, k, a, 0.42 * u, 0.26 * u, sk, bulge=0.2)
        L.poly(ell_pts(*(hp + (k - hp) * ((0.5 if O.get('sandal') else 0.78) - 0.03)), 0.44 * u, 0.1 * u, np.arctan2(*(k - hp)[::-1]) + np.pi / 2, 12), shade(pc, 0.25), alpha=0.6)   # turned-up hem
        if O.get('sock'): tube(L, a + (k - a) * 0.22, a, 0.3 * u, 0.28 * u, O['sock'], bulge=0, line=False)
    else:
        tube(L, hp, k, 0.86 * u, 0.6 * u, pc, bulge=0.05); tube(L, k, a, 0.6 * u, 0.5 * u, pc, bulge=0.02)
        L.stroke([tuple(k + (hp - k) * 0.15), tuple(k), tuple(k + (a - k) * 0.12)], shade(pc, 0.4), u * 0.03, alpha=0.6)   # knee crease
    if O.get('sandal'):
        sole = [(a[0] - 0.28 * u * f, a[1] + 0.12 * u), (a[0] + 0.58 * u * f, a[1] + 0.12 * u), (a[0] + 0.55 * u * f, a[1] + 0.2 * u), (a[0] - 0.3 * u * f, a[1] + 0.2 * u)]
        L.poly([(a[0] - 0.25 * u * f, a[1] - 0.15 * u), (a[0] + 0.2 * u * f, a[1] - 0.1 * u), (a[0] + 0.55 * u * f, a[1] + 0.12 * u), (a[0] - 0.28 * u * f, a[1] + 0.12 * u)], shade(CAST_SK(O), 0.1) if far else CAST_SK(O), grad=0.3, light=LT)
        L.poly(sole, O['boot'], grad=0.3, light=LT); L.stroke([(a[0] - 0.1 * u * f, a[1] - 0.05 * u), (a[0] + 0.3 * u * f, a[1] + 0.08 * u)], shade(O['boot'], 0.3), u * 0.06)
    else: _boot(L, a, f, u, shade(O['boot'], 0.15) if far else O['boot'], O)


def CAST_SK(O): return O.get('_skin', '#C88A62')


def _arm(L, J, s, f, u, O, grip=False):
    sh, e, w = J[s + 'sh'], J[s + 'el'], J[s + 'wr']
    far = s == 'f'; sc = shade(O['shirt'], 0.2) if far else O['shirt']; sk = shade(CAST_SK(O), 0.15) if far else CAST_SK(O)
    if O['sleeve'] == 'short':
        m_ = sh + (e - sh) * 0.45; tube(L, sh, m_, 0.66 * u, 0.56 * u, sc, bulge=0.05); tube(L, m_, e, 0.5 * u, 0.44 * u, sk, bulge=0.1)
    else: tube(L, sh, e, 0.62 * u, 0.5 * u, sc, bulge=0.08)
    if O['sleeve'] in ('rolled', 'short'):
        r = e + (w - e) * 0.2
        tube(L, e, w, 0.46 * u, 0.32 * u, sk, bulge=0.22)
        if O['sleeve'] == 'rolled': L.poly(ell_pts(*(e + (r - e) * 0.3), 0.3 * u, 0.16 * u, np.arctan2(*(w - e)[::-1]) + np.pi / 2, 12), light(sc, 0.15), grad=0.3, light=LT)   # rolled cuff
        if not O.get('child') and O['sleeve'] == 'rolled':
            for k in range(10): p = e + (w - e) * (0.3 + 0.06 * k); L.stroke([tuple(p), tuple(p + np.array([0.05, -0.04]) * u)], shade(sk, 0.4), u * 0.012, alpha=0.4)   # forearm hair
    else:
        tube(L, e, w, 0.5 * u, 0.4 * u, sc, bulge=0.04)
        L.stroke([tuple(e + (sh - e) * 0.2), tuple(e), tuple(e + (w - e) * 0.2)], shade(sc, 0.35), u * 0.03, alpha=0.5)   # elbow crease
        if O.get('suit') and not O.get('tunic'): c0 = w + (e - w) * 0.1; L.stroke([tuple(c0), tuple(w)], '#F2F0EA' if not far else '#C8C6C0', u * 0.36)   # shirt cuff
    d = w - e; ang = np.arctan2(d[1], d[0])
    hand(L, w[0], w[1], u * 0.95, ang, grip=grip, col=sk)


def _back_head(L, c, u, who, f, ex=None):
    C = dict(CAST[who]); C.update(ex or {}); H = C.get('hat_col', '#B8A27C')
    L.poly(ell_pts(c[0], c[1] + 0.05 * u, 0.4 * u, 0.48 * u, 0, 20), C['hair'], grad=0.3, light=LT)
    for k in range(10): L.stroke([(c[0] - 0.3 * u + k * 0.065 * u, c[1] - 0.1 * u), (c[0] - 0.3 * u + k * 0.06 * u, c[1] + 0.4 * u)], C.get('hair_hi', C['hair']), u * 0.015, alpha=0.5)
    L.poly(ell_pts(c[0] + 0.36 * u * f, c[1] + 0.08 * u, 0.08 * u, 0.14 * u, 0, 10), C['skin'], grad=0.3, light=LT)   # ear
    L.rect(c[0] - 0.22 * u, c[1] + 0.42 * u, c[0] + 0.22 * u, c[1] + 0.75 * u, shade(C['skin'], 0.1), rough=0)   # nape
    if C.get('long_hair'): L.poly([(c[0] - 0.42 * u, c[1] - 0.2 * u), (c[0] - 0.5 * u, c[1] + 0.9 * u), (c[0] + 0.5 * u, c[1] + 0.9 * u), (c[0] + 0.42 * u, c[1] - 0.2 * u)], C['hair'], grad=0.3, light=LT); [L.stroke([(c[0] - 0.35 * u + k * 0.08 * u, c[1] - 0.2 * u), (c[0] - 0.4 * u + k * 0.09 * u, c[1] + 0.85 * u)], C['hair_hi'], u * 0.015, alpha=0.5) for k in range(10)]
    if not C.get('hat_kind'): return
    if C['hat_kind'] == 'helmet1896':
        cr = [(c[0] - 0.46 * u, c[1] - 0.25 * u), (c[0] - 0.42 * u, c[1] - 0.8 * u), (c[0] - 0.2 * u, c[1] - 1.12 * u), (c[0], c[1] - 1.2 * u), (c[0] + 0.2 * u, c[1] - 1.12 * u), (c[0] + 0.44 * u, c[1] - 0.8 * u), (c[0] + 0.5 * u, c[1] - 0.25 * u)]
        L.poly(cr, H, grad=0.4, light=LT); outline(L, cr, u * 0.02, alpha=0.5); L.stroke([(c[0] - 0.5 * u, c[1] - 0.25 * u), (c[0] + 0.55 * u, c[1] - 0.25 * u)], shade(H, 0.3), u * 0.08)
        L.poly(ell_pts(c[0] + 0.1 * u, c[1] - 0.6 * u, 0.12 * u, 0.15 * u, 0, 10), '#C8C8D0'); L.ellipse(c[0], c[1] - 1.22 * u, 0.06 * u, 0.06 * u, '#C8C8D0'); return
    brim = [(c[0] + np.cos(a) * 0.95 * u, c[1] - 0.3 * u + np.sin(a) * 0.17 * u) for a in np.linspace(0, 2 * np.pi, 30)]
    L.poly(brim, H, grad=0.35, light=LT); outline(L, brim, u * 0.02, alpha=0.5)
    cr = [(c[0] - 0.4 * u, c[1] - 0.33 * u), (c[0] - 0.36 * u, c[1] - 0.66 * u), (c[0], c[1] - 0.8 * u), (c[0] + 0.36 * u, c[1] - 0.66 * u), (c[0] + 0.42 * u, c[1] - 0.34 * u)]
    L.poly(cr, light(H, 0.05), grad=0.35, light=LT); L.stroke([(c[0] - 0.4 * u, c[1] - 0.4 * u), (c[0] + 0.42 * u, c[1] - 0.4 * u)], C.get('band', '#5A3A24'), u * 0.05)


def _print(L, pts, u, pc):
    for p in pts:
        r = u * np.random.uniform(0.07, 0.11); a0 = np.random.uniform(0, 6.3)
        L.stroke([tuple(p), (p[0] + np.cos(a0 + 2) * r * 1.6, p[1] + np.sin(a0 + 2) * r * 1.2)], pc[1], r * 0.5, r * 0.1, alpha=0.8)
        for j in range(5): a = a0 + j * 1.2566; L.poly(ell_pts(p[0] + np.cos(a) * r * 0.6, p[1] + np.sin(a) * r * 0.6, r * 0.45, r * 0.28, a, 8), pc[0], grad=0.3, light=LT)
        L.ellipse(p[0], p[1], r * 0.18, r * 0.18, '#F2D060')


def _torso(L, J, up, side, u, O, f, back=False):
    n, hp = J['neck'], J['hip']
    pts = [n + side * 0.3 * u + up * 0.22 * u, n + side * 0.72 * u + up * 0.02 * u, n + side * 0.74 * u - up * 0.4 * u, hp + side * 0.6 * u, hp - side * 0.55 * u, n - side * 0.66 * u - up * 0.4 * u, n - side * 0.62 * u + up * 0.02 * u, n - side * 0.3 * u + up * 0.22 * u]
    pts = [tuple(p) for p in pts]
    L.poly(pts, O['shirt'], grad=0.35, light=LT); outline(L, pts, max(1, u * 0.03), alpha=0.55)
    L.poly([pts[4], pts[5], tuple(np.array(pts[5]) + side * 0.35 * u), tuple(np.array(pts[4]) + side * 0.3 * u)], shade(O['shirt'], 0.3), alpha=0.5)   # far side in shadow
    for k in range(4): a = n + side * (-0.4 + k * 0.3) * u + up * -0.6 * u; L.stroke([tuple(a), tuple(a + (hp - n) * 0.6 + side * 0.05 * u)], shade(O['shirt'], 0.25), u * 0.025, alpha=0.4)   # folds
    if back: L.stroke([tuple(n + up * -0.4 * u), tuple(hp + up * 0.3 * u)], shade(O['shirt'], 0.3), u * 0.04, alpha=0.5)   # back seam
    if O.get('shawl'):   # knitted shawl over the shoulders, crossed at the chest, fringed point at the back/front
        sc = O['shawl']; sw = [tuple(n + side * 0.85 * u + up * 0.05 * u), tuple(n + side * 0.2 * u + up * 0.2 * u), tuple(n - side * 0.2 * u + up * 0.2 * u), tuple(n - side * 0.8 * u + up * 0.05 * u), tuple(n - side * 0.7 * u - up * 1.3 * u), tuple(n - up * 1.7 * u), tuple(n + side * 0.75 * u - up * 1.3 * u)]
        L.poly(sw, sc, grad=0.35, light=LT); outline(L, sw, max(1, u * 0.025), alpha=0.5)
        for k in range(8): a = n + side * (-0.6 + k * 0.17) * u - up * 0.1 * u; L.stroke([tuple(a), tuple(a + (n - up * 1.6 * u - a) * 0.8)], shade(sc, 0.25), u * 0.02, alpha=0.45)
        for k in range(12): t = k / 11; p = np.array(sw[4]) + (np.array(sw[5]) - np.array(sw[4])) * t if t < 0.5 else np.array(sw[5]) + (np.array(sw[6]) - np.array(sw[5])) * (t - 0.5) * 2; L.stroke([tuple(p), tuple(p - up * 0.18 * u)], shade(sc, 0.15), u * 0.025)
    if O.get('print') and not back:
        _print(L, [n + (hp - n) * t + side * sx * u for t, sx in zip(np.random.uniform(0.12, 0.95, 16), np.random.uniform(-0.5, 0.55, 16))], u, O['print'])
    if O.get('braces'):
        for o in (-0.3, 0.32): L.stroke([tuple(n + side * o * u + up * -0.3 * u), tuple(hp + side * o * 0.9 * u)], O['braces'], u * 0.12)
    # waistband + seat of the shorts/trousers
    wb = [tuple(hp + side * 0.62 * u + up * 0.35 * u), tuple(hp + side * 0.62 * u - up * 0.4 * u), tuple(hp - side * 0.58 * u - up * 0.4 * u), tuple(hp - side * 0.58 * u + up * 0.35 * u)]
    if O['legs'] == 'skirt':
        sl = 3.1 if O.get('long_skirt') else 1.3
        wb = [tuple(hp + side * 0.62 * u + up * 0.4 * u), tuple(hp + side * (0.75 + sl * 0.12) * u - up * sl * u), tuple(hp - side * (0.7 + sl * 0.12) * u - up * sl * u), tuple(hp - side * 0.58 * u + up * 0.4 * u)]
        L.poly(wb, O['pants'], grad=0.3, light=LT, smooth=False)
        if O.get('print') and O.get('long_skirt') and O['pants'] == O['shirt']: _print(L, [hp + side * np.random.uniform(-0.6, 0.7) * u - up * np.random.uniform(0.0, sl - 0.3) * u for _ in range(14)], u, O['print'])
        if O.get('apron'): L.poly([tuple(hp + side * 0.5 * u + up * 0.3 * u), tuple(hp - side * 0.45 * u + up * 0.3 * u), tuple(hp - side * 0.55 * u - up * 2.6 * u), tuple(hp + side * 0.6 * u - up * 2.6 * u)], O['apron'], grad=0.3, light=LT)
        if O.get('long_skirt') and O['pants'] != O['shirt']: L.stroke([tuple(hp + side * 0.75 * u - up * (sl - 0.25) * u), tuple(hp - side * 0.7 * u - up * (sl - 0.25) * u)], light(O['pants'], 0.35), u * 0.08, alpha=0.8)   # lavalava hem band
        for k in range(7): t = -0.55 + k * 0.18; L.stroke([tuple(hp + side * t * u + up * 0.35 * u), tuple(hp + side * t * 1.5 * u - up * (sl - 0.02) * u)], shade(O['pants'], 0.35), u * 0.03, alpha=0.6)   # pleats
    else:
        L.poly(wb, O['pants'], grad=0.3, light=LT); outline(L, wb, max(1, u * 0.03), alpha=0.5)
    if O.get('belt'): L.stroke([wb[0], wb[3]], O['belt'], u * 0.14); L.rect(*(hp + side * 0.12 * u + up * 0.3 * u), *(hp + side * 0.3 * u + up * 0.42 * u), '#B8A060', rough=0) if False else None
    if O.get('suit'):   # jacket skirt over the waistband: front edges, hem below the hip, side pockets with flaps
        hem = [tuple(hp + side * 0.68 * u + up * 0.4 * u), tuple(hp + side * 0.7 * u - up * 0.55 * u), tuple(hp - side * 0.64 * u - up * 0.55 * u), tuple(hp - side * 0.6 * u + up * 0.4 * u)]
        L.poly(hem, O['shirt'], grad=0.35, light=LT, smooth=False); outline(L, hem, max(1, u * 0.03), alpha=0.5)
        if not back:
            for d in (-1, 1): p = hp + side * d * 0.38 * u - up * 0.05 * u; L.poly([tuple(p - side * 0.2 * u), tuple(p + side * 0.2 * u), tuple(p + side * 0.2 * u - up * 0.12 * u), tuple(p - side * 0.2 * u - up * 0.12 * u)], shade(O['shirt'], 0.15), smooth=False); L.stroke([tuple(p - side * 0.2 * u), tuple(p + side * 0.2 * u)], shade(O['shirt'], 0.45), u * 0.02)
            if O.get('belt'): L.stroke([tuple(hp + side * 0.66 * u + up * 0.3 * u), tuple(hp - side * 0.6 * u + up * 0.3 * u)], O['belt'], u * 0.12)
    if O.get('dust', True):
        for k in range(50): p = hp + side * np.random.uniform(-0.6, 0.6) * u + up * np.random.uniform(-0.3, 2.4) * u; L.ellipse(p[0], p[1], u * 0.012, u * 0.012, '#C8946A', alpha=0.3)   # red dust


def _collar(L, J, up, side, u, O, who, back):
    n = J['neck']; c = O['shirt']
    if back and CAST[who].get('long_hair'): return
    if back: L.poly([tuple(n + side * 0.32 * u + up * 0.26 * u), tuple(n - side * 0.32 * u + up * 0.26 * u), tuple(n - side * 0.34 * u + up * 0.1 * u), tuple(n + side * 0.34 * u + up * 0.1 * u)], light(c, 0.1), grad=0.3, light=LT); return
    if O.get('sailor'):   # navy jumper: square blue flap collar with three white tapes, black silk neckerchief in a V
        for d in (-1, 1):
            pts = [tuple(n + side * d * 0.34 * u + up * 0.28 * u), tuple(n + side * d * 0.56 * u + up * 0.0 * u), tuple(n + side * d * 0.5 * u - up * 0.3 * u), tuple(n - up * 0.95 * u), tuple(n + side * d * 0.02 * u + up * 0.1 * u)]
            L.poly(pts, '#1E2A4A', grad=0.3, light=LT, smooth=False)
            for k in range(2): L.stroke([tuple(n + side * d * (0.5 - k * 0.06) * u - up * (0.02 + k * 0.05) * u), tuple(n - up * (0.82 - k * 0.1) * u)], '#F4F2EC', u * 0.025, alpha=0.9)
        L.poly([tuple(n + side * 0.14 * u - up * 0.55 * u), tuple(n - side * 0.14 * u - up * 0.55 * u), tuple(n - side * 0.05 * u - up * 1.2 * u), tuple(n + side * 0.05 * u - up * 1.2 * u)], '#121214', grad=0.3, light=LT)   # neckerchief
        L.poly(ell_pts(*(n - up * 0.6 * u), 0.1 * u, 0.07 * u, 0, 10), '#2A2A30')
        return
    if O.get('suit') and O.get('tunic'):   # gendarme tunic: stand collar, two rows of brass buttons
        L.poly([tuple(n + side * 0.3 * u + up * 0.3 * u), tuple(n - side * 0.3 * u + up * 0.3 * u), tuple(n - side * 0.32 * u + up * 0.08 * u), tuple(n + side * 0.32 * u + up * 0.08 * u)], shade(c, 0.1), grad=0.3, light=LT)
        for d in (-0.16, 0.16):
            for k in range(5): p = n + side * d * u - up * (0.3 + k * 0.42) * u; L.ellipse(p[0], p[1], u * 0.045, u * 0.045, '#E8C04A')
        return
    if O.get('suit'):   # 1920s suit: white shirt V, tie, notched lapels, waistcoat, pocket square, buttons
        L.poly([tuple(n + side * 0.22 * u + up * 0.24 * u), tuple(n - side * 0.22 * u + up * 0.24 * u), tuple(n - up * 0.95 * u)], '#F2F0EA', grad=0.2, light=LT)
        L.poly([tuple(n + side * 0.16 * u - up * 0.35 * u), tuple(n - side * 0.16 * u - up * 0.35 * u), tuple(n - up * 1.0 * u)], shade(c, 0.1) if not O.get('stout') else '#8A7A5A', grad=0.2, light=LT)   # waistcoat
        if O.get('tie'): L.poly([tuple(n + side * 0.06 * u + up * 0.16 * u), tuple(n - side * 0.06 * u + up * 0.16 * u), tuple(n - side * 0.09 * u - up * 0.7 * u), tuple(n - up * 0.82 * u), tuple(n + side * 0.09 * u - up * 0.7 * u)], O['tie'], grad=0.3, light=LT, smooth=False); L.poly(ell_pts(*(n + up * 0.12 * u), 0.08 * u, 0.06 * u, 0, 10), shade(O['tie'], 0.15))
        for d in (-1, 1):   # lapels
            L.poly([tuple(n + side * d * 0.24 * u + up * 0.26 * u), tuple(n + side * d * 0.5 * u + up * 0.02 * u), tuple(n + side * d * 0.36 * u - up * 0.12 * u), tuple(n + side * d * 0.44 * u - up * 0.2 * u), tuple(n + side * d * 0.06 * u - up * 1.15 * u), tuple(n + side * d * 0.12 * u - up * 0.2 * u)], light(c, 0.08), grad=0.35, light=LT, smooth=False)
            L.stroke([tuple(n + side * d * 0.36 * u - up * 0.12 * u), tuple(n + side * d * 0.06 * u - up * 1.15 * u)], shade(c, 0.4), u * 0.02, alpha=0.7)
        for k in range(2): p = n - side * 0.1 * u - up * (1.3 + k * 0.4) * u; L.ellipse(p[0], p[1], u * 0.04, u * 0.04, shade(c, 0.5))
        pk = n + side * 0.42 * u - up * 0.55 * u; L.poly([tuple(pk - side * 0.14 * u), tuple(pk + side * 0.14 * u), tuple(pk + side * 0.1 * u + up * 0.12 * u), tuple(pk - side * 0.02 * u + up * 0.16 * u)], '#F4F0E8' if not O.get('stout') else '#C8B88A', smooth=False)   # pocket square
        if not O.get('stout'): L.stroke([tuple(n - side * 0.2 * u - up * 0.9 * u), tuple(n - side * 0.4 * u - up * 1.0 * u)], '#C8A040', u * 0.025, alpha=0.9)   # watch chain
        return
    if O['sleeve'] == 'rolled':   # open work-shirt collar
        for d in (-1, 1): L.poly([tuple(n + side * d * 0.05 * u + up * 0.1 * u), tuple(n + side * d * 0.32 * u + up * 0.3 * u), tuple(n + side * d * 0.46 * u + up * 0.12 * u), tuple(n + side * d * 0.14 * u - up * 0.2 * u)], light(c, 0.15), grad=0.3, light=LT)
        L.poly([tuple(n + side * 0.06 * u + up * 0.12 * u), tuple(n - side * 0.06 * u + up * 0.12 * u), tuple(n - up * 0.28 * u)], CAST[who]['skin'], alpha=0.9)
        for k in range(3): p = n - up * (0.4 + k * 0.45) * u; L.ellipse(p[0], p[1], u * 0.035, u * 0.035, '#E8E2D4')
        for d in (-1, 1): p = n + side * d * 0.36 * u - up * 0.55 * u; L.rect(p[0] - 0.18 * u, p[1] - 0.06 * u, p[0] + 0.18 * u, p[1] + 0.28 * u, shade(c, 0.08), rough=0); L.stroke([(p[0] - 0.19 * u, p[1]), (p[0] + 0.19 * u, p[1])], shade(c, 0.45), u * 0.025)   # chest pockets
    elif O['sleeve'] == 'short':   # T-shirt crew neck, or a uniform polo collar
        L.poly([tuple(n + side * 0.32 * u + up * 0.26 * u), tuple(n - up * 0.02 * u), tuple(n - side * 0.32 * u + up * 0.26 * u), tuple(n - side * 0.26 * u + up * 0.3 * u), tuple(n + up * 0.06 * u), tuple(n + side * 0.26 * u + up * 0.3 * u)], shade(c, 0.2), grad=0.2, light=LT)
        if O['legs'] == 'trousers':
            for d in (-1, 1): L.poly([tuple(n + up * 0.1 * u), tuple(n + side * d * 0.34 * u + up * 0.3 * u), tuple(n + side * d * 0.36 * u + up * 0.05 * u)], light(c, 0.15))
            b0 = n - side * 0.42 * u - up * 0.5 * u; L.poly([tuple(b0 - side * 0.13 * u), tuple(b0 + side * 0.13 * u), tuple(b0 + side * 0.13 * u - up * 0.08 * u), tuple(b0 - side * 0.13 * u - up * 0.08 * u)], '#E8C04A', smooth=False)   # name badge
    else:
        L.poly([tuple(n + side * 0.3 * u + up * 0.26 * u), tuple(n - side * 0.3 * u + up * 0.26 * u), tuple(n - side * 0.3 * u + up * 0.14 * u), tuple(n + side * 0.3 * u + up * 0.14 * u)], shade(c, 0.12), grad=0.2, light=LT)   # grandad neckband
        for k in range(3): p = n - up * (0.05 + k * 0.22) * u; L.ellipse(p[0], p[1], u * 0.03, u * 0.03, '#B8A888')


def figure(L, x, base, h, who, pose='stand', facing=1, expr='neutral', look=None, hold=None, rng=None, blink=0.0, mouth=None, view='34', tint=None):
    rng = rng if rng is not None else np.random.default_rng(3)
    O = dict(OUTFIT[who]); u = h / (6.0 if O.get('child') else 7.4); f = facing; P = POSES[pose]; O['_skin'] = CAST[who]['skin']
    ex = {'no_bust': True}
    if tint:   # night / moonlight: pull every local colour toward the tint so the figure sits in the scene
        col, amt = tint; from illus import mix
        for k in ('shirt', 'pants', 'boot', 'sock', 'belt', 'braces', '_skin'):
            if O.get(k): O[k] = mix(O[k], col, amt)
        C = CAST[who]
        for k in ('skin', 'hair', 'hair_hi', 'hat_col', 'top', 'lips', 'blush'):
            if C.get(k): ex[k] = mix(C[k], col, amt * (0.8 if k == 'skin' else 1))
    J, up, side = joints(x, base, u, P, f, 0.74 if O.get('child') else 1.0)
    back = view == 'back'
    near, farr = ('f', 'n') if back else ('n', 'f')
    np.random.seed(int(rng.integers(1 << 30)))
    # far limbs
    _arm(L, J, farr, f, u, O, grip=P.get('club', False)); _leg(L, J, farr, f, u, O)
    if O['legs'] == 'skirt': _leg(L, J, near, f, u, O)   # legs go under a skirt
    _torso(L, J, up, side, u, O, f, back)
    if O['legs'] != 'skirt': _leg(L, J, near, f, u, O)
    if back: _back_head(L, J['head'], u, who, f, ex)
    else: portrait(L, J['head'][0], J['head'][1], u, who, expr, look=look or (1, 0.05), blink=blink, mouth=mouth, flip=(f < 0), rng=rng, extra=ex)
    _collar(L, J, up, side, u, O, who, back)
    # held props
    if P.get('club'):
        w = (J['nwr'] + J['fwr']) / 2; d = np.array([P['club'][0] * f, P['club'][1]]); d = d / np.linalg.norm(d)
        tip = w + d * u * 3.6
        L.stroke([tuple(w), tuple(tip)], '#3A3A40', u * 0.07, u * 0.05); L.stroke([tuple(w), tuple(w + d * u * 0.7)], '#1E1E22', u * 0.12)
        L.poly(ell_pts(tip[0] + 0.15 * u * f, tip[1], 0.24 * u, 0.1 * u, 0, 10), '#B8BCC4', grad=0.4, light=LT)   # club head
    _arm(L, J, near, f, u, O, grip=hold is not None or P.get('club', False))
    if hold == 'dropper':   # glass eyedropper with a red rubber bulb, tip pointing forward and down
        w = J['nwr'] + np.array([0.25 * u * f, -0.05 * u]); tip = w + np.array([1.3 * u * f, 0.55 * u])
        L.stroke([tuple(w), tuple(tip)], '#D8E8F0', u * 0.16, u * 0.06, alpha=0.9); L.stroke([tuple(w + (tip - w) * 0.3), tuple(tip)], '#F4F0E0', u * 0.07, u * 0.03, alpha=0.8)
        L.poly(ell_pts(w[0] - 0.12 * u * f, w[1] - 0.05 * u, 0.28 * u, 0.2 * u, 0.4 * f, 12), '#C9302C', grad=0.4, light=LT)
    if hold == 'mug':
        w = J['nwr'] + np.array([0.35 * u * f, -0.1 * u]); L.rect(w[0] - 0.22 * u, w[1] - 0.3 * u, w[0] + 0.22 * u, w[1] + 0.25 * u, '#C9502C', grad=0.4, light=LT, rough=0)
        L.stroke([(w[0] - 0.1 * u, w[1] - 0.4 * u), (w[0] - 0.05 * u, w[1] - 0.8 * u)], '#FFFFFF', u * 0.05, alpha=0.3)   # steam
    elif hold == 'lantern':
        w = J['nwr'] + np.array([0.2 * u * f, 0.3 * u]); L.stroke([tuple(J['nwr']), tuple(w)], '#2A2A2A', u * 0.03)
        L.rect(w[0] - 0.22 * u, w[1], w[0] + 0.22 * u, w[1] + 0.55 * u, '#FFD27A', rough=0); L.rect(w[0] - 0.26 * u, w[1] - 0.05 * u, w[0] + 0.26 * u, w[1] + 0.06 * u, '#3A3A3A', rough=0)
        L.rect(w[0] - 0.26 * u, w[1] + 0.52 * u, w[0] + 0.26 * u, w[1] + 0.62 * u, '#3A3A3A', rough=0); L.glow(w[0], w[1] + 0.3 * u, u * 2.6, '#FFC870', 0.55)
    elif hold == 'paper':
        a, b = J['nwr'], J['fwr']; c = (a + b) / 2
        pts = [(c[0] - 1.1 * u, c[1] - 1.2 * u), (c[0] + 1.1 * u, c[1] - 1.3 * u), (c[0] + 1.15 * u, c[1] + 0.4 * u), (c[0] - 1.05 * u, c[1] + 0.5 * u)]
        L.poly(pts, '#EEE8D8', grad=0.3, light=LT); outline(L, pts, u * 0.02, alpha=0.5)
        L.rect(c[0] - 0.9 * u, c[1] - 1.05 * u, c[0] + 0.9 * u, c[1] - 0.8 * u, '#3A3A3A', rough=0)   # masthead
        for k in range(9): L.stroke([(c[0] - 0.9 * u, c[1] - 0.6 * u + k * 0.11 * u), (c[0] + (0.2 if k % 3 == 2 else 0.9) * u, c[1] - 0.6 * u + k * 0.11 * u)], '#8A8478', u * 0.03, alpha=0.7)
        L.rect(c[0] + 0.3 * u, c[1] - 0.6 * u, c[0] + 0.9 * u, c[1] - 0.1 * u, '#A89A80', rough=0)   # photo
        for s in ('n', 'f'): hand(L, J[s + 'wr'][0], J[s + 'wr'][1], u * 0.95, -np.pi / 2, grip=True, col=O['_skin'])
    elif hold == 'case':   # leather suitcase hanging from the near hand
        w = J['nwr']; L.rect(w[0] - 0.9 * u, w[1] + 0.25 * u, w[0] + 0.9 * u, w[1] + 1.5 * u, '#7A4A2A', grad=0.4, light=LT, rough=0)
        L.stroke([(w[0] - 0.25 * u, w[1] + 0.25 * u), (w[0], w[1] - 0.05 * u), (w[0] + 0.25 * u, w[1] + 0.25 * u)], '#4A2A18', u * 0.09)
        for d in (-0.6, 0.6): L.rect(w[0] + d * u - 0.08 * u, w[1] + 0.25 * u, w[0] + d * u + 0.08 * u, w[1] + 1.5 * u, '#4A2A18', rough=0); L.rect(w[0] + d * u - 0.1 * u, w[1] + 0.32 * u, w[0] + d * u + 0.1 * u, w[1] + 0.42 * u, '#D8B050', rough=0)
        L.poly(ell_pts(w[0] - 0.3 * u, w[1] + 0.9 * u, 0.22 * u, 0.15 * u, 0, 10), '#E8DCC0', alpha=0.8)   # travel label
        hand(L, w[0], w[1], u * 0.95, np.pi / 2, grip=True, col=O['_skin'])
    elif hold == 'envelope':   # fat envelope of banknotes held out
        w = J['nwr'] + np.array([0.4 * u * f, -0.1 * u]); pts = [(w[0] - 0.55 * u, w[1] - 0.32 * u), (w[0] + 0.55 * u, w[1] - 0.38 * u), (w[0] + 0.58 * u, w[1] + 0.3 * u), (w[0] - 0.52 * u, w[1] + 0.34 * u)]
        L.poly(pts, '#E8DCC0', grad=0.35, light=LT); outline(L, pts, u * 0.02, alpha=0.5); L.stroke([pts[0], (w[0], w[1]), pts[1]], '#B8A888', u * 0.03)
        for k in range(4): L.rect(w[0] - 0.45 * u + k * 0.06 * u, w[1] - 0.52 * u + k * 0.03 * u, w[0] + 0.35 * u + k * 0.06 * u, w[1] - 0.3 * u, '#9AB08A' if k % 2 else '#B8C8A0', rough=0)   # franc notes peeking out
        hand(L, J['nwr'][0], J['nwr'][1], u * 0.95, 0.0 if f > 0 else np.pi, grip=True, col=O['_skin'])
    elif hold == 'hammer':   # claw hammer in the near hand, head beyond the fist along the forearm
        w = J['nwr']; d = _dir(P['nf'], f); hd = w + d * u * 1.0
        L.stroke([tuple(w - d * u * 0.2), tuple(hd)], '#A87A4A', u * 0.12, u * 0.1); nrm = np.array([-d[1], d[0]])
        L.poly([tuple(hd + nrm * u * 0.35), tuple(hd - nrm * u * 0.3), tuple(hd - nrm * u * 0.3 + d * u * 0.22), tuple(hd + nrm * u * 0.35 + d * u * 0.22)], '#5A5E64', grad=0.4, light=LT, smooth=False)
        hand(L, w[0], w[1], u * 0.95, np.arctan2(d[1], d[0]), grip=True, col=O['_skin'])
    elif hold == 'pot':   # pot of steaming pitch held in both hands, tipped forward
        c = (J['nwr'] + J['fwr']) / 2 + np.array([0.3 * u * f, 0.1 * u])
        L.poly([(c[0] - 0.55 * u, c[1] - 0.5 * u), (c[0] + 0.55 * u, c[1] - 0.6 * u), (c[0] + 0.5 * u, c[1] + 0.3 * u), (c[0] - 0.48 * u, c[1] + 0.36 * u)], '#3A3A40', grad=0.45, light=LT)
        L.poly(ell_pts(c[0], c[1] - 0.55 * u, 0.55 * u, 0.12 * u, -0.1 * f, 14), '#16120F')
        for k in range(3): x0 = c[0] - 0.3 * u + k * 0.3 * u; L.stroke([(x0, c[1] - 0.7 * u), (x0 + 0.1 * u, c[1] - 1.1 * u), (x0 - 0.05 * u, c[1] - 1.5 * u)], '#F4F4F0', u * 0.07, u * 0.02, alpha=0.4)
        for s in ('n', 'f'): hand(L, J[s + 'wr'][0], J[s + 'wr'][1], u * 0.95, 0.0 if f > 0 else np.pi, grip=True, col=O['_skin'])
        lip = (c[0] + 0.58 * u * f, c[1] - 0.58 * u); L.poly(ell_pts(lip[0], lip[1], 0.12 * u, 0.08 * u, 0, 10), '#16120F')
        L.stroke([lip, (lip[0] + 0.35 * u * f, lip[1] + 0.3 * u), (lip[0] + 0.45 * u * f, lip[1] + 1.2 * u), (lip[0] + 0.45 * u * f, lip[1] + 2.4 * u)], '#16120F', u * 0.2, u * 0.08); L.stroke([(lip[0] + 0.3 * u * f, lip[1] + 0.3 * u), (lip[0] + 0.4 * u * f, lip[1] + 1.4 * u)], '#5A6A7A', u * 0.04, alpha=0.7)   # ribbon of hot pitch with a cool glint
    elif hold == 'cane':   # ebony walking cane with a silver knob, tip on the ground ahead
        w = J['nwr']; tip = np.array([w[0] + 0.5 * u * f, J['nwr'][1] + 3.2 * u])
        L.stroke([tuple(w + np.array([0, -0.15 * u])), tuple(tip)], '#1A1414', u * 0.09, u * 0.07); L.ellipse(w[0], w[1] - 0.18 * u, 0.1 * u, 0.08 * u, '#C8C8D0')
        hand(L, w[0], w[1], u * 0.95, np.pi / 2, grip=True, col=O['_skin'])
    elif hold == 'flag':   # red warning flag on a short pole, held up ahead
        w = J['nwr']; top = w + np.array([0.6 * u * f, -2.6 * u]); L.stroke([tuple(w + np.array([-0.1 * u * f, 0.6 * u])), tuple(top)], '#6A4A2A', u * 0.07)
        fl = [tuple(top), (top[0] + 1.3 * u * f, top[1] + 0.15 * u), (top[0] + 1.2 * u * f, top[1] + 0.75 * u), (top[0], top[1] + 0.8 * u)]
        L.poly(fl, '#C9302C', grad=0.35, light=LT); outline(L, fl, u * 0.02, alpha=0.5)
        hand(L, w[0], w[1], u * 0.95, -np.pi / 2, grip=True, col=O['_skin'])
    elif hold == 'parasol':   # black lace parasol over the shoulder
        w = J['nwr']; top = w + np.array([-1.1 * u * f, -3.9 * u]); L.stroke([tuple(w), tuple(top)], '#2A2A2E', u * 0.05)
        can = [(top[0] + np.cos(a) * 1.5 * u, top[1] + np.sin(a) * 0.7 * u + 0.25 * u) for a in np.linspace(np.pi, 2 * np.pi, 16)]
        L.poly(can + [(top[0] + 1.5 * u, top[1] + 0.4 * u), (top[0] - 1.5 * u, top[1] + 0.4 * u)], '#1E1C22', grad=0.4, light=LT)
        for k in range(6): a = np.pi + k * np.pi / 5; L.stroke([tuple(top), (top[0] + np.cos(a) * 1.5 * u, top[1] + 0.4 * u)], '#3A3640', u * 0.02)
        for xx in np.linspace(-1.5, 1.5, 14): L.poly(ell_pts(top[0] + xx * u, top[1] + 0.45 * u, 0.1 * u, 0.06 * u, 0, 6), '#3A3640')
        hand(L, w[0], w[1], u * 0.95, -np.pi / 2, grip=True, col=O['_skin'])
    elif hold == 'saw':   # carpenter's handsaw
        w = J['nwr']; d = _dir(P['nf'], f); e = w + d * u * 2.2; nrm = np.array([-d[1], d[0]]) * u * 0.35
        L.poly([tuple(w), tuple(e), tuple(e + nrm * 0.5), tuple(w + nrm)], '#B8BCC4', grad=0.4, light=LT, smooth=False); L.rect(w[0] - 0.15 * u, w[1] - 0.2 * u, w[0] + 0.15 * u, w[1] + 0.2 * u, '#A86A3A', rough=0)
        hand(L, w[0], w[1], u * 0.95, np.arctan2(d[1], d[0]), grip=True, col=O['_skin'])
    elif hold == 'hook':   # herpetologist's snake hook: long aluminium rod, rubber grip, blunt L-shaped tip held low and away
        w = J['nwr']; d = np.array([0.8 * f, 0.6]); d = d / np.linalg.norm(d); tip = w + d * u * 4.2; back = w - d * u * 0.9
        L.stroke([tuple(back), tuple(tip)], '#3A3E44', u * 0.12, u * 0.1); L.stroke([tuple(back), tuple(tip)], '#C8CCD4', u * 0.08, u * 0.06); L.stroke([tuple(back + np.array([0, -u * 0.03])), tuple(tip + np.array([0, -u * 0.03]))], '#F4F6F8', u * 0.025, alpha=0.6)
        L.stroke([tuple(back), tuple(w + d * u * 0.4)], '#1E1E22', u * 0.12)
        L.stroke([tuple(tip), tuple(tip + np.array([0.45 * u * f, -0.12 * u]))], '#3A3E44', u * 0.12, u * 0.1); L.stroke([tuple(tip), tuple(tip + np.array([0.45 * u * f, -0.12 * u]))], '#C8CCD4', u * 0.08, u * 0.06)
        hand(L, w[0], w[1], u * 0.95, np.arctan2(d[1], d[0]), grip=True, col=O['_skin'])
    elif hold == 'binoculars':   # field binoculars raised to the eyes: two olive barrels, black eyecups, blue-glinting objective lenses
        c = J['head'] + np.array([0.58 * u * f, 0.1 * u])
        for s in ('n', 'f'): hand(L, J[s + 'wr'][0], J[s + 'wr'][1], u * 0.95, -np.pi / 2, grip=True, col=O['_skin'])
        for d, col in ((-0.1, '#2A2E26'), (0.08, '#3A4232')):
            o = c + np.array([-0.06 * u * f, d * u]); e = o + np.array([0.62 * u * f, 0.04 * u])
            L.stroke([tuple(o), tuple(e)], col, u * 0.26, u * 0.3); L.stroke([tuple(o + np.array([0, -0.08 * u])), tuple(e + np.array([0, -0.09 * u]))], light(col, 0.3), u * 0.04, alpha=0.6)
            L.poly(ell_pts(e[0], e[1], 0.05 * u, 0.15 * u, 0, 10), '#4A7AA8', grad=0.5, light=LT); L.ellipse(e[0] - 0.01 * u * f, e[1] - 0.06 * u, 0.02 * u, 0.03 * u, '#FFFFFF', alpha=0.8)
            L.ellipse(o[0], o[1], 0.07 * u, 0.12 * u, '#121214')
        for s in ('n', 'f'): q = J[s + 'wr'] + np.array([0.05 * u * f, -0.32 * u]); L.poly(ell_pts(q[0], q[1], 0.16 * u, 0.1 * u, 0, 10), O['_skin'], grad=0.4, light=LT)   # fingers wrapped over the barrels
        L.stroke([tuple(J['head'] + np.array([-0.1 * u * f, -0.1 * u])), tuple(c + np.array([0.1 * u * f, 0.25 * u])), tuple(J['neck'] + np.array([0.15 * u * f, 0.4 * u]))], '#3A2E22', u * 0.03, alpha=0.7)   # neck strap
    elif hold == 'opal':
        w = J['nwr'] + _dir(P['nf'], f) * u * 0.6; L.poly(ell_pts(w[0], w[1], 0.22 * u, 0.16 * u, 0.4, 12), '#3AA8C8', grad=0.5, light=LT)
        for c in ('#4AE0A0', '#E84A6A', '#5A7AF0'): L.ellipse(w[0] + rng.uniform(-0.1, 0.1) * u, w[1] + rng.uniform(-0.06, 0.06) * u, 0.06 * u, 0.04 * u, c, alpha=0.8)
        L.glow(w[0], w[1], u * 1.4, '#7AE8E0', 0.5)
    return J
