"""Level-2 close-up portrait rig (head and shoulders, 3/4 view facing right; flip=True faces left).
Built in head units: cranium + jaw masses, eye sockets, lidded eyes with iris/pupil/catch-light, nose planes,
expressive mouth shapes, ear, hair masses with strand highlights, neck, shoulders and clothing with folds.
One sun upper right; cool violet shadows, warm lights, rim light, variable line weight.
Expressions: neutral, smile, grin, focus, surprise, talk, cheeks (mouth full).  blink 0..1.  mouth 0..1 open (talk)."""
import numpy as np
from illus import mix, shade, light, ell_pts, outline, INK
LINE_INK = INK

CAST = {
    'lucia': dict(skin='#E8B08A', hair='#2A1A12', hair_hi='#6A4430', iris='#5A3A1E', female=True, long_hair=True, age=16,
                  top='#C9302C', top2='#E8504A', top_kind='party', lips='#C8605A', blush='#F0907A'),
    'ranger': dict(skin='#D89A74', hair='#6A3A22', hair_hi='#9A6040', iris='#3A6A4A', female=True, long_hair=False, bun=True, age=34,
                   top='#B8A878', top2='#4A5A3A', top_kind='uniform', lips='#B8605A', blush='#E08A70', hat_kind='campaign', hat_col='#8A6E48'),
    'driller': dict(skin='#E4A280', hair='#4A3A2E', hair_hi='#6E5A48', iris='#4A5A6A', female=False, long_hair=False, age=45,
                    top='#3A4048', top2='#4E5A42', top_kind='padded', lips='#A85A48', blush='#E08A6A', moustache=True, stubble=True, hat_kind='ushanka'),
    'keeper': dict(skin='#E8B494', hair='#7A5A3A', hair_hi='#A8845A', iris='#4A6A8A', female=False, long_hair=False, age=40,
                   top='#C9302C', top2='#2E3440', top_kind='parka', lips='#A8604E', blush='#F08A74', stubble=True, beard=True, hat_kind='hood'),
    'builder': dict(skin='#D8A07A', hair='#4A3424', hair_hi='#7A5A40', iris='#5A6A4A', female=False, long_hair=False, age=35,
                    top='#8A6A48', top2='#5A4632', top_kind='hide', lips='#A8604E', blush='#E08A6A', beard=True, braid=True),
    'guide': dict(skin='#F0C4A4', hair='#B8784A', hair_hi='#D89A68', iris='#4A7A5A', female=True, long_hair=True, age=30,
                  top='#2E5A3A', top2='#C8B060', top_kind='fleece', lips='#C46A60', blush='#F0907A', hat_kind='beanie', hat_col='#C9502C'),
    'researcher': dict(skin='#B87A52', hair='#2A1A12', hair_hi='#5A3A26', iris='#4A2E1E', female=True, long_hair=False, bun=True, age=32,
                       top='#7AAAC4', top2='#3A5A6A', top_kind='uniform', lips='#A85048', blush='#D8806A', hat_kind='campaign', hat_col='#D8C8A0'),
    'ciranger': dict(skin='#A86E48', hair='#1A1410', hair_hi='#3A2E26', iris='#2A1A10', female=False, long_hair=False, age=38,
                     top='#6A7A4A', top2='#3A4A2A', top_kind='uniform', lips='#9A5A48', blush='#C87A5A', stubble=True, hat_kind='campaign', hat_col='#4E5A3A'),
    'grower': dict(skin='#C68A60', hair='#3A2A20', hair_hi='#6A5040', iris='#4A3020', female=False, long_hair=False, age=45,
                   top='#EFE6D4', top2='#2E2E3C', top_kind='waistcoat', lips='#9A5A48', blush='#D07A5A', moustache=True, hat='#E0C98E', stubble=True),
    'mohr': dict(skin='#EEC0A0', hair='#6A4428', hair_hi='#9A6A44', iris='#4A6A8A', female=False, long_hair=False, age=26,
                 top='#1E1E26', top2='#F2F0EA', top_kind='cassock', lips='#B86A5A', blush='#F09A80', full_hair=True),
    'gruber': dict(skin='#E8B494', hair='#3A2A1E', hair_hi='#6A5038', iris='#5A4A32', female=False, long_hair=False, age=31,
                   top='#2E3A4E', top2='#7A2E2A', top_kind='coat1818', lips='#A8604E', blush='#E08A70', stubble=False, sideburns=True, full_hair=True),
    'tilly': dict(skin='#F2C8A8', hair='#C8A060', hair_hi='#ECD08A', iris='#4A7AAA', female=True, long_hair=True, age=10,
                  top='#F4A0B8', top2='#FFFFFF', top_kind='tee', lips='#D88078', blush='#F4A090', clip='#3AB0C8'),
    'tilly_school': dict(skin='#F2C8A8', hair='#C8A060', hair_hi='#ECD08A', iris='#4A7AAA', female=True, long_hair=True, age=10,
                         top='#F4F4F0', top2='#2A3A6A', top_kind='school', lips='#D88078', blush='#F4A090', clip='#C9302C'),
    'orville': dict(skin='#ECBC9C', hair='#2E241C', hair_hi='#5A4A3A', iris='#4A5A6A', female=False, long_hair=False, age=32,
                    top='#2E2C30', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True, full_hair=True),
    'wilbur': dict(skin='#E8B494', hair='#3A2E24', hair_hi='#6A5A48', iris='#5A6A7A', female=False, long_hair=False, age=36,
                   top='#34302E', top2='#F4F2EC', top_kind='suit1903', lips='#A0604E', blush='#E08A70', hat_kind='flatcap', hat_col='#4A443E'),
    'opalminer': dict(skin='#C88A62', hair='#8A8A86', hair_hi='#B8B8B2', iris='#4A6A8A', female=False, long_hair=False, age=55,
                      top='#6E8EAE', top2='#C8B48A', top_kind='workshirt', lips='#9A5A48', blush='#D07A5A', stubble=True, hat_kind='bushhat', hat_col='#B8A27C'),
    'opalboy': dict(skin='#E0A07A', hair='#6A4428', hair_hi='#9A6A44', iris='#5A6A4A', female=False, long_hair=False, age=14,
                    top='#EDE2C8', top2='#5A3A24', top_kind='braces', lips='#C07060', blush='#F08A70', hat_kind='bushhat', hat_col='#6A4A30', band='#3A2618', full_hair=True),
    'tilly_mum': dict(skin='#F0C4A4', hair='#8A5A32', hair_hi='#B8844E', iris='#4A6A8A', female=True, long_hair=True, age=40,
                      top='#3AA0B8', top2='#FFFFFF', top_kind='tee', lips='#C86A60', blush='#F0907A'),
    'tilly_dad': dict(skin='#ECBC9C', hair='#5A4030', hair_hi='#8A6A50', iris='#5A6A7A', female=False, long_hair=False, age=42,
                      top='#E8E0C8', top2='#C9502C', top_kind='tee', lips='#A8604E', blush='#E8907A', stubble=True, full_hair=True),
    'hotel_staff': dict(skin='#C68A60', hair='#1E1410', hair_hi='#3A2A20', iris='#2A1A10', female=False, long_hair=False, age=28,
                        top='#2E6A5A', top2='#E8C04A', top_kind='uniform', lips='#9A5A48', blush='#C87A5A', full_hair=True),
    'lustig': dict(skin='#E8B898', hair='#1E1A18', hair_hi='#4A4038', iris='#3A3A40', female=False, long_hair=False, age=35,
                   top='#2A2C38', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True, hat_kind='fedora', hat_col='#3A3A44', band='#1A1A1E'),
    'lustig_bare': dict(skin='#E8B898', hair='#1E1A18', hair_hi='#4A4038', iris='#3A3A40', female=False, long_hair=False, age=35,
                   top='#2A2C38', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True),
    'poisson': dict(skin='#ECB494', hair='#7A6A5A', hair_hi='#A8988A', iris='#5A6A5A', female=False, long_hair=False, age=52,
                    top='#5A4A3A', top2='#F2EEE4', top_kind='suit1903', lips='#B06A5A', blush='#F09A80', moustache=True, stubble=False, hat_kind='bowler', hat_col='#2A2624'),
    'dealer1': dict(skin='#E0A888', hair='#4A3A2E', hair_hi='#7A6A5A', iris='#4A4A3A', female=False, long_hair=False, age=46,
                    top='#3A4A3A', top2='#F2EEE4', top_kind='suit1903', lips='#A8604E', blush='#E08A70', hat_kind='bowler', hat_col='#3A3430'),
    'dealer2': dict(skin='#D8A07E', hair='#8A8A86', hair_hi='#B8B8B2', iris='#4A5A6A', female=False, long_hair=False, age=60,
                    top='#4A4440', top2='#F2EEE4', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='flatcap', hat_col='#5A5048'),
    'gendarme': dict(skin='#E4AC8A', hair='#2E241C', hair_hi='#5A4A3A', iris='#3A4A5A', female=False, long_hair=False, age=34,
                     top='#1E2A4A', top2='#E8C04A', top_kind='uniform', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='kepi', hat_col='#1E2A4A', band='#C9302C'),
    'sina': dict(skin='#A8704A', hair='#1A1412', hair_hi='#4A3A30', iris='#2A1A12', female=True, long_hair=True, age=34,
                 top='#2E8A8A', top2='#F4F0E8', top_kind='tee', lips='#A85A50', blush='#C87A60', print=('#F4F0E8', '#1E5A4A'), flower='#E83A4A'),
    'tavita': dict(skin='#9A643E', hair='#141010', hair_hi='#3A302A', iris='#2A1A12', female=False, long_hair=False, age=40,
                   top='#C9502C', top2='#F4F0E8', top_kind='tee', lips='#9A5A48', blush='#B87A5A', full_hair=True, print=('#F2E2A0', '#2E4A3A')),
    'losa': dict(skin='#AA724C', hair='#1A1412', hair_hi='#4A3A30', iris='#2A1A12', female=True, long_hair=True, age=9,
                 top='#F2D060', top2='#FFFFFF', top_kind='tee', lips='#B86A5A', blush='#D88A70', flower='#F4F0E8'),
    'matai1892': dict(skin='#946038', hair='#2A2420', hair_hi='#5A4A3A', iris='#2A1A12', female=False, long_hair=False, age=55,
                      top='#F2EEE4', top2='#8A3A2A', top_kind='tee', lips='#9A5A48', blush='#B87A5A', full_hair=True, moustache=True),
    'annie': dict(skin='#F2CDB4', hair='#8A3A1E', hair_hi='#C06A3A', iris='#4A7A6A', female=True, long_hair=False, bun=True, age=17,
                  top='#E8E2D4', top2='#5A6A8A', top_kind='shawl1892', lips='#C86A60', blush='#F0907A', freckles=True),
    'annie_old': dict(skin='#EBC2A8', hair='#6A3A26', hair_hi='#9A6A4A', iris='#4A7A6A', female=True, long_hair=False, bun=True, age=38,
                  top='#E8E2D4', top2='#6A3A3A', top_kind='shawl1892', lips='#B86A5A', blush='#E8907A'),
    'anthony': dict(skin='#F0C8AE', hair='#6A3A22', hair_hi='#9A5A3A', iris='#4A6A7A', female=False, long_hair=False, age=15,
                    top='#E8DCC4', top2='#4A3A2A', top_kind='braces', lips='#C07060', blush='#F08A70', hat_kind='flatcap', hat_col='#5A5048', full_hair=True),
    'philip': dict(skin='#F2CCB2', hair='#A85A2E', hair_hi='#D08A4A', iris='#4A6A7A', female=False, long_hair=False, age=11,
                   top='#D8D0BC', top2='#3A4A5A', top_kind='braces', lips='#C87060', blush='#F49A80', full_hair=True, freckles=True),
    'inspector': dict(skin='#E8B898', hair='#5A4A3A', hair_hi='#8A7A6A', iris='#4A5A6A', female=False, long_hair=False, age=48,
                      top='#1E2440', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='kepi', hat_col='#1E2440', band='#C8A040'),
    'researcher': dict(skin='#D8A888', hair='#3A2A22', hair_hi='#6A5A4A', iris='#3A4A3A', female=True, long_hair=True, age=42,
                       top='#7A4A6A', top2='#E8E0D0', top_kind='tee', lips='#B86A5A', blush='#E8907A', glasses=True, print=None),
    'annie_girl': dict(skin='#F2CDB4', hair='#A84A26', hair_hi='#D07A4A', iris='#4A7A6A', female=True, long_hair=True, age=8,
                       top='#E8E2D4', top2='#8A6A4A', top_kind='shawl1892', lips='#C86A60', blush='#F0907A', freckles=True),
    'farmer1945': dict(skin='#E4A47E', hair='#6E5A48', hair_hi='#9A8470', iris='#4A6A8A', female=False, long_hair=False, age=40,
                       top='#C9A27A', top2='#3A5A8A', top_kind='braces', lips='#A8604E', blush='#E8907A', stubble=True, hat_kind='bushhat', hat_col='#6E5A40', band='#3A2E22'),
    'clara1945': dict(skin='#F0C4A4', hair='#7A4A2A', hair_hi='#A8704A', iris='#4A6A5A', female=True, long_hair=False, bun=True, age=38,
                      top='#7AA0C8', top2='#F4F0E8', top_kind='tee', lips='#C0605A', blush='#F0907A'),
    'prof1927': dict(skin='#EEB494', hair='#5A4A3E', hair_hi='#8A7A6A', iris='#4A5A6A', female=False, long_hair=False, age=48,
                     top='#4A3E34', top2='#F2EEE4', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True, glasses=True),
    'custodian': dict(skin='#EEB898', hair='#D8D4CC', hair_hi='#F2EEE6', iris='#4A6A8A', female=False, long_hair=False, age=62,
                      top='#D8DEE4', top2='#5A4A3A', top_kind='braces', lips='#B07060', blush='#F0907A', glasses=True, full_hair=True, stubble=False),
    'student': dict(skin='#C89070', hair='#2A1A12', hair_hi='#5A3A26', iris='#3A2A1A', female=True, long_hair=True, age=21,
                    top='#3A6A9A', top2='#F4F2EC', top_kind='tee', lips='#C06A60', blush='#F0907A', clip='#E8C040'),
    'sarah': dict(skin='#F0C8B0', hair='#3A2E2A', hair_hi='#6A5A50', iris='#4A3A2A', female=True, long_hair=False, bun=True, age=46,
                  top='#1E1C22', top2='#2E2A34', top_kind='shawl1892', lips='#A8605A', blush='#E8A090'),
    'sarah_old': dict(skin='#F0CCB8', hair='#B8B4B0', hair_hi='#E8E4E0', iris='#4A3A2A', female=True, long_hair=False, bun=True, age=80,
                      top='#1E1C22', top2='#3A3640', top_kind='shawl1892', lips='#A8706A', blush='#E8A898', glasses=True),
    'carpenter': dict(skin='#D89A74', hair='#6A4A2E', hair_hi='#9A7A54', iris='#4A5A6A', female=False, long_hair=False, age=34,
                      top='#C8B898', top2='#5A3A24', top_kind='braces', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='flatcap', hat_col='#6A5A48'),
    'bia': dict(skin='#B87A56', hair='#1E140E', hair_hi='#4A3220', iris='#3A2618', female=True, long_hair=False, bun=True, age=36,
                top='#C8B488', top2='#6A5A3A', top_kind='workshirt', lips='#A85A50', blush='#D8806A', hat_kind='bushhat', hat_col='#8A7A54', band='#4A3A26', glasses=True),
    'sailor': dict(skin='#A86E4A', hair='#1A120C', hair_hi='#3A2A1E', iris='#2A1A10', female=False, long_hair=False, age=24,
                   top='#F4F2EC', top2='#1E2A4A', top_kind='uniform', lips='#9A5A48', blush='#C87A5A', hat_kind='sailor', hat_col='#F4F2EC', band='#1E2A4A'),
    'keeper1920': dict(skin='#D8A07A', hair='#5A4A3A', hair_hi='#8A7A6A', iris='#3A4A5A', female=False, long_hair=False, age=50,
                       top='#2A3450', top2='#E8E2D4', top_kind='suit1903', lips='#A0604E', blush='#E08A70', moustache=True, stubble=True, hat_kind='peaked', hat_col='#2A3450', band='#C8A040'),
    'sakha': dict(skin='#D8A07E', hair='#1A1210', hair_hi='#3E2E24', iris='#2A1A10', female=True, long_hair=False, bun=False, age=34,
                  top='#C9A27A', top2='#2E3A5A', top_kind='padded', lips='#B0605A', blush='#F08A7A', hat_kind='foxhat', beads=True, hat_col='#C8743A'),
    'sakha_summer': dict(skin='#D49A76', hair='#1A1210', hair_hi='#3E2E24', iris='#2A1A10', female=True, long_hair=False, braid=True, age=34,
                  top='#E8DCC0', top2='#3A6A8A', top_kind='workshirt', lips='#B0605A', blush='#F08A7A'),
    'wegener': dict(skin='#ECBC9C', hair='#3A2A1E', hair_hi='#6A5240', iris='#5A6A7A', female=False, long_hair=False, age=31,
                    top='#2E3440', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', full_hair=True),
    'wegener_ice': dict(skin='#E8B494', hair='#3A2A1E', hair_hi='#6A5240', iris='#5A6A7A', female=False, long_hair=False, age=50,
                    top='#4A5A6A', top2='#E8E0D0', top_kind='parka', patch=None, lips='#A8604E', blush='#F08A74', stubble=True, beard=True, hat_kind='hood'),
    'critic1': dict(skin='#EEB494', hair='#B8B4AC', hair_hi='#E0DCD4', iris='#4A5A6A', female=False, long_hair=False, age=62,
                    top='#2A2A30', top2='#F2EEE4', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, beard=True, glasses=True),
    'critic2': dict(skin='#E8AC8C', hair='#5A4A3E', hair_hi='#8A7A6A', iris='#3A2A1A', female=False, long_hair=False, age=55,
                    top='#3A3430', top2='#F2EEE4', top_kind='suit1903', lips='#A0604E', blush='#E08A70', moustache=True, full_hair=True),
    'galileo': dict(skin='#E8AC88', hair='#7A4A2A', hair_hi='#A8704A', iris='#4A3A2A', female=False, long_hair=False, age=46,
                    top='#1A1614', top2='#3A2A22', top_kind='gown1610', lips='#A8604E', blush='#E8907A', moustache=True, beard=True),
    'louis_lumiere': dict(skin='#ECBC9C', hair='#2A201A', hair_hi='#5A4A3A', iris='#3A2A1A', female=False, long_hair=False, age=31,
                    top='#2A2C38', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True),
    'parisienne': dict(skin='#F2CDB4', hair='#6A3E2A', hair_hi='#9A6A4A', iris='#3A5A4A', female=True, long_hair=False, bun=True, age=27,
                    top='#6A2E4A', top2='#9A5A6A', top_kind='shawl1892', lips='#C0605A', blush='#F0A090'),
    'boulevardier': dict(skin='#E8B494', hair='#4A3A2E', hair_hi='#7A6A5A', iris='#4A5A6A', female=False, long_hair=False, age=40,
                    top='#3A3430', top2='#F2EEE4', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='bowler', hat_col='#2A2624'),
    'jackson': dict(skin='#E8B494', hair='#E8E4DC', hair_hi='#FFFFFF', iris='#3A5A7A', female=False, long_hair=False, age=67,
                    top='#1A1A20', top2='#2A2A30', top_kind='coat1818', lips='#A0604E', blush='#D88A70', full_hair=True),
    'clerk1835': dict(skin='#EEBC9C', hair='#6A4A30', hair_hi='#9A7A5A', iris='#4A5A6A', female=False, long_hair=False, age=34,
                    top='#5A4030', top2='#C8B48A', top_kind='coat1818', lips='#A8604E', blush='#E8907A', sideburns=True, glasses=True),
    'merchant1837': dict(skin='#E8AC8C', hair='#3A2E26', hair_hi='#6A5A4A', iris='#3A2A1A', female=False, long_hair=False, age=48,
                    top='#2A3A2E', top2='#B8A070', top_kind='coat1818', lips='#A0604E', blush='#E08A70', sideburns=True, stubble=True),
    'blanchard': dict(skin='#EEBC9C', hair='#7A6A5A', hair_hi='#A89A8A', iris='#4A5A6A', female=False, long_hair=False, age=39,
                    top='#2A3A6A', top2='#E8D8B0', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'washington': dict(skin='#EEC0A0', hair='#ECE8E2', hair_hi='#FFFFFF', iris='#4A5A6A', female=False, long_hair=False, age=60,
                    top='#1E1A1A', top2='#2A2626', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'jefferson': dict(skin='#F0C0A0', hair='#B8724A', hair_hi='#D8946A', iris='#4A5A6A', female=False, long_hair=False, age=49,
                    top='#5A4A3A', top2='#C8A878', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'adams': dict(skin='#E8AC8C', hair='#C8C4BC', hair_hi='#E8E4DC', iris='#4A5A6A', female=False, long_hair=False, age=57,
                    top='#3A3A2E', top2='#A89A6A', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'madison': dict(skin='#EEBC9C', hair='#9A9890', hair_hi='#C8C4BC', iris='#4A5A6A', female=False, long_hair=False, age=41,
                    top='#2A2A30', top2='#6A5A4A', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'monroe': dict(skin='#E8B494', hair='#6A5A4A', hair_hi='#9A8A7A', iris='#4A5A6A', female=False, long_hair=False, age=34,
                    top='#3A2A2A', top2='#C8B48A', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'philly1793': dict(skin='#F2CDB4', hair='#5A3A26', hair_hi='#8A6A4A', iris='#3A5A6A', female=True, long_hair=False, bun=True, age=24,
                    top='#4A6A8A', top2='#8A6A5A', top_kind='shawl1892', lips='#C0605A', blush='#F0A090', freckles=True),
    'navvy': dict(skin='#D8956E', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=30,
                    top='#8A7A5A', top2='#E8DCC0', top_kind='braces', lips='#A8604E', blush='#E08A70', stubble=True, sideburns=True, hat_kind='flatcap', hat_col='#4A4038'),
    'driver1863': dict(skin='#C88A6A', hair='#3A2A1E', hair_hi='#6A5240', iris='#3A4A5A', female=False, long_hair=False, age=42,
                    top='#2A3040', top2='#5A5A64', top_kind='workshirt', lips='#9A5A48', blush='#C87A5A', stubble=True, beard=True, hat_kind='flatcap', hat_col='#1E2028'),
    'gent1863': dict(skin='#EEBC9C', hair='#5A3E2A', hair_hi='#8A6A4A', iris='#4A5A6A', female=False, long_hair=False, age=36,
                    top='#2A2C38', top2='#B8A070', top_kind='coat1818', lips='#A8604E', blush='#E08A70', sideburns=True, moustache=True, hat_kind='bowler', hat_col='#1A1A1E'),
    'lady1863': dict(skin='#F2CDB4', hair='#3A2A22', hair_hi='#6A5A4A', iris='#4A6A5A', female=True, long_hair=False, bun=True, age=30,
                    top='#2E5A4A', top2='#6A4A3A', top_kind='shawl1892', lips='#C0605A', blush='#F0A090'),
    'leonard': dict(skin='#F0D0BC', hair='#6A4A30', hair_hi='#9A7A5A', iris='#4A6A8A', female=False, long_hair=False, age=14,
                    top='#D8E0E8', top2='#8AA0B8', top_kind='tee', lips='#C08A80', blush='#E8C0B0', full_hair=True),
    'banting': dict(skin='#ECBC9C', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=30,
                    top='#3A3A44', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', full_hair=True),
    'collip': dict(skin='#EEBC9C', hair='#2A201A', hair_hi='#5A4A3A', iris='#3A2A1A', female=False, long_hair=False, age=29,
                    top='#F4F6F8', top2='#5A6A7A', top_kind='workshirt', lips='#A8604E', blush='#E08A70', glasses=True),
    'nurse1922': dict(skin='#F2CDB4', hair='#7A4A2A', hair_hi='#A8704A', iris='#3A5A4A', female=True, long_hair=False, bun=True, age=26,
                    top='#F4F6F8', top2='#5A7AA0', top_kind='uniform', lips='#C0605A', blush='#F0A090'),
    'best': dict(skin='#EEC0A0', hair='#8A6A40', hair_hi='#B89A6A', iris='#4A6A8A', female=False, long_hair=False, age=22,
                    top='#F4F6F8', top2='#5A6A7A', top_kind='workshirt', lips='#A8604E', blush='#E08A70', full_hair=True),
    'bedford': dict(skin='#EEC4A8', hair='#D8D4CC', hair_hi='#F4F0EA', iris='#5A6A7A', female=False, long_hair=False, age=73,
                    top='#4A4E58', top2='#F2F0EA', top_kind='suit1903', lips='#B07A6A', blush='#E8A090', glasses=True),
    'cryotech': dict(skin='#E8B898', hair='#3A2A1E', hair_hi='#6A5240', iris='#4A3A2A', female=False, long_hair=False, age=40,
                    top='#F4F6F8', top2='#3A5A7A', top_kind='workshirt', lips='#A8604E', blush='#E08A70', full_hair=True),
    'driver1970': dict(skin='#D8A07A', hair='#5A4030', hair_hi='#8A6A4A', iris='#3A2A1A', female=False, long_hair=False, age=35,
                    top='#6A8AA8', top2='#3A4A5A', top_kind='workshirt', lips='#A8604E', blush='#E08A70', moustache=True, sideburns=True, full_hair=True),
    'alcortech': dict(skin='#C8946E', hair='#1E1814', hair_hi='#4A3A2E', iris='#2A1A12', female=True, long_hair=False, bun=True, age=34,
                    top='#3A8A9A', top2='#2A5A6A', top_kind='uniform', lips='#A85A50', blush='#D8806A', glasses=True),
    'deforest': dict(skin='#EEC0A0', hair='#2A1E18', hair_hi='#5A4636', iris='#3A2A1A', female=False, long_hair=False, age=36,
                    top='#2A2C38', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True),
    'caruso': dict(skin='#E0A882', hair='#1A1410', hair_hi='#4A3A2E', iris='#2A1A12', female=False, long_hair=False, age=36,
                    top='#16161C', top2='#F4F2EC', top_kind='suit1903', lips='#B0604E', blush='#E08A70', moustache=True, full_hair=True),
    'soprano1910': dict(skin='#F2CDB4', hair='#2A1A14', hair_hi='#5A4030', iris='#3A2A1A', female=True, long_hair=False, bun=True, age=30,
                    top='#8A1A24', top2='#4A0E14', top_kind='shawl1892', lips='#C0404A', blush='#F0907A'),
    'operator1910': dict(skin='#F0CCB0', hair='#7A5A3A', hair_hi='#A8845A', iris='#4A6A8A', female=False, long_hair=False, age=22,
                    top='#F4F2EC', top2='#2A3A5A', top_kind='waistcoat', lips='#B07060', blush='#F0907A', full_hair=True),
    'operafan': dict(skin='#B8805A', hair='#1A1410', hair_hi='#4A3A2E', iris='#2A1A12', female=True, long_hair=True, age=28,
                    top='#2E4A8A', top2='#F4F0E8', top_kind='tee', lips='#B85A5A', blush='#D8806A'),
    'esasci': dict(skin='#EEC0A0', hair='#6A5A4A', hair_hi='#9A8A7A', iris='#4A6A8A', female=False, long_hair=False, age=48,
                    top='#9AB4D0', top2='#2A3A5A', top_kind='workshirt', lips='#A8604E', blush='#E08A70', glasses=True, beard=True),
    'esasci2': dict(skin='#E8B48E', hair='#3A2418', hair_hi='#6A4A34', iris='#3A2A1A', female=True, long_hair=True, age=36,
                    top='#2A3448', top2='#C8D0DC', top_kind='tee', lips='#B85A5A', blush='#E8907A'),
    'lady1759': dict(skin='#F4D4C0', hair='#E8E0D4', hair_hi='#FFFFFF', iris='#4A6A8A', female=True, long_hair=False, bun=True, age=28,
                    top='#4A7A8A', top2='#2A4A5A', top_kind='shawl1892', lips='#C0505A', blush='#F09A90'),
    'gent1759': dict(skin='#EEC0A0', hair='#ECE8E2', hair_hi='#FFFFFF', iris='#4A5A6A', female=False, long_hair=False, age=40,
                    top='#3A4A6A', top2='#C8A878', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'librarian1759': dict(skin='#ECBC9C', hair='#C8C4BC', hair_hi='#E8E4DC', iris='#3A2A1A', female=False, long_hair=False, age=52,
                    top='#1E1A1A', top2='#2A2626', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True, glasses=True),
    'sloane': dict(skin='#EEC4A8', hair='#ECE8E2', hair_hi='#FFFFFF', iris='#4A3A2A', female=False, long_hair=True, age=70,
                    top='#5A1A1A', top2='#C8A878', top_kind='coat1818', lips='#A86A5E', blush='#E8A090'),
    'visitor_now': dict(skin='#8A5A3A', hair='#141010', hair_hi='#3A2E2A', iris='#2A1A12', female=False, long_hair=False, age=30,
                    top='#C9502C', top2='#F4F0E8', top_kind='tee', lips='#8A4A3A', blush='#A86A4A', full_hair=True, stubble=True, print=None),
    'senator1919': dict(skin='#ECBC9C', hair='#8A847C', hair_hi='#B8B4AC', iris='#4A5A6A', female=False, long_hair=False, age=55,
                    top='#2A2C38', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True),
    'wctu1919': dict(skin='#F0CCB4', hair='#A8A49C', hair_hi='#D8D4CC', iris='#4A5A6A', female=True, long_hair=False, bun=True, age=50,
                    top='#2A2630', top2='#4A3A4A', top_kind='shawl1892', lips='#B8605A', blush='#E8A090', glasses=True),
    'agent1920': dict(skin='#E8B494', hair='#2A1E18', hair_hi='#5A4636', iris='#3A2A1A', female=False, long_hair=False, age=34,
                    top='#3A3A44', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', hat_kind='fedora', hat_col='#2A2A30', band='#1A1A1E'),
    'bartender1920': dict(skin='#E0A882', hair='#3A2A1E', hair_hi='#6A5240', iris='#3A2A1A', female=False, long_hair=False, age=45,
                    top='#F4F2EC', top2='#2A2A30', top_kind='waistcoat', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True),
    'flapper': dict(skin='#F2CDB4', hair='#1A1410', hair_hi='#4A3A2E', iris='#3A2A1A', female=True, long_hair=False, age=24,
                    top='#C8A040', top2='#2A1A10', top_kind='party', lips='#C0303A', blush='#F09A88'),
    'celebrant1933': dict(skin='#ECBC9C', hair='#5A4030', hair_hi='#8A6A4A', iris='#4A5A6A', female=False, long_hair=False, age=40,
                    top='#4A4440', top2='#F2EEE4', top_kind='suit1903', lips='#A8604E', blush='#E08A70', hat_kind='fedora', hat_col='#5A5048', band='#1A1A1E'),
    'cook': dict(skin='#E8B090', hair='#E0DCD4', hair_hi='#F4F0EA', iris='#4A5A6A', female=False, long_hair=False, age=44,
                    top='#1E2A4A', top2='#E8D8A8', top_kind='coat1818', lips='#A8604E', blush='#E08A70', full_hair=True),
    'sailor1773': dict(skin='#D89A74', hair='#5A4030', hair_hi='#8A6A4A', iris='#3A2A1A', female=False, long_hair=False, age=26,
                    top='#3A4A5A', top2='#2A3440', top_kind='padded', lips='#A8604E', blush='#E8806A', stubble=True, hat_kind='beanie', hat_col='#8A2A2A'),
    'wales': dict(skin='#ECBC9C', hair='#8A6A4A', hair_hi='#B89A7A', iris='#4A5A6A', female=False, long_hair=False, age=39,
                    top='#5A4030', top2='#C8B48A', top_kind='coat1818', lips='#A8604E', blush='#E8907A', full_hair=True, glasses=True),
    'ely': dict(skin='#ECBC9C', hair='#6A4A30', hair_hi='#9A7A5A', iris='#4A6A8A', female=False, long_hair=False, age=24,
                    top='#6A4428', top2='#3A2A1E', top_kind='padded', lips='#A8604E', blush='#E08A70', hat_kind='flatcap', hat_col='#4A3020'),
    'pond': dict(skin='#E8B494', hair='#8A847C', hair_hi='#B8B4AC', iris='#4A5A6A', female=False, long_hair=False, age=55,
                    top='#1E2A4A', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='peaked', hat_col='#1E2A4A', band='#C8A040'),
    'nhsci': dict(skin='#ECBC9C', hair='#7A6A5A', hair_hi='#A89A8A', iris='#4A5A6A', female=False, long_hair=False, age=50,
                    top='#2A3A5A', top2='#E8E8EC', top_kind='workshirt', lips='#A8604E', blush='#E08A70', moustache=True, full_hair=True),
    'astro2006': dict(skin='#E0A882', hair='#3A2418', hair_hi='#6A4A34', iris='#3A2A1A', female=True, long_hair=True, age=42,
                    top='#5A2A3A', top2='#E8E0D8', top_kind='tee', print=None, lips='#B85A5A', blush='#E8907A', glasses=True),
    'arnold': dict(skin='#E8B494', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=33,
                    top='#3A3028', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='bowler', hat_col='#2A2420'),
    'constable1896': dict(skin='#ECB896', hair='#5A4030', hair_hi='#8A6A50', iris='#4A5A6A', female=False, long_hair=False, age=40,
                    top='#1A1E2E', top2='#1A1E2E', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True, hat_kind='helmet1896'),
    'villager1896': dict(skin='#F0C4A4', hair='#6A4A30', hair_hi='#9A7A5A', iris='#5A6A4A', female=True, long_hair=False, age=36,
                    top='#E8E2D4', top2='#5A3A4A', top_kind='shawl1892', lips='#B85A5A', blush='#E8907A', bun=True),
    'magistrate1896': dict(skin='#ECBC9C', hair='#D8D4CC', hair_hi='#F4F0E8', iris='#4A5A6A', female=False, long_hair=False, age=62,
                    top='#1A1A1E', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, beard=True, glasses=True),
    'flagman': dict(skin='#E0A882', hair='#5A4030', hair_hi='#8A6A50', iris='#4A5A4A', female=False, long_hair=False, age=45,
                    top='#6A5A44', top2='#E8DCC0', top_kind='braces', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='flatcap', hat_col='#4A4038'),
    'mamie1954': dict(skin='#F0C4A4', hair='#8A6A4A', hair_hi='#B89A7A', iris='#5A7AA0', female=True, long_hair=False, age=57,
                    top='#2A4A8A', top2='#F4F2EC', top_kind='suit1903', lips='#C8404A', blush='#F09080', bangs=True, pearls=True),
    'shipwright1954': dict(skin='#E0A07A', hair='#3A2A1E', hair_hi='#6A5240', iris='#4A5A6A', female=False, long_hair=False, age=40,
                    top='#5A6A8A', top2='#E8DCC0', top_kind='workshirt', lips='#A8604E', blush='#E08A70', hat_kind='flatcap', hat_col='#3A3A44'),
    'signalman1955': dict(skin='#ECBC9C', hair='#3A2A1E', hair_hi='#6A5240', iris='#4A5A6A', female=False, long_hair=False, age=22,
                    top='#1E2A4A', top2='#F4F2EC', top_kind='uniform', lips='#A8604E', blush='#E08A70', hat_kind='sailor', hat_col='#F4F2EC', band='#1E2A4A'),
    'officer1958': dict(skin='#ECBC9C', hair='#5A4030', hair_hi='#8A6A50', iris='#4A5A6A', female=False, long_hair=False, age=37,
                    top='#B8A478', top2='#B8A478', top_kind='uniform', lips='#A8604E', blush='#E08A70', hat_kind='peaked', hat_col='#B8A478', band='#C8A040'),
    'druggist1943': dict(skin='#ECBC9C', hair='#5A4030', hair_hi='#8A6A50', iris='#4A5A6A', female=False, long_hair=False, age=48,
                    top='#3A3A44', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True, glasses=True, hat_kind='fedora', hat_col='#4A3A2A'),
    'woman1943': dict(skin='#F0C4A4', hair='#7A4A2A', hair_hi='#A8784A', iris='#4A6A5A', female=True, long_hair=True, age=30,
                    top='#8A2A2A', top2='#E8DCC0', top_kind='padded', lips='#C8404A', blush='#F0907A'),
    'piccard': dict(skin='#ECBC9C', hair='#5A4030', hair_hi='#8A6A50', iris='#4A5A6A', female=False, long_hair=False, age=37,
                    top='#3A4A5A', top2='#E8E4DA', top_kind='workshirt', lips='#A8604E', blush='#E8907A', glasses=True),
    'walsh': dict(skin='#E8B494', hair='#3A2A1E', hair_hi='#6A5240', iris='#4A5A6A', female=False, long_hair=False, age=28,
                    top='#B8A478', top2='#B8A478', top_kind='uniform', lips='#A8604E', blush='#E08A70', full_hair=True),
    'marshall1848': dict(skin='#D89A74', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=37,
                    top='#6A5A44', top2='#E8DCC0', top_kind='braces', lips='#A8604E', blush='#C87A5A', moustache=True, beard=True, hat_kind='campaign', hat_col='#6A5038'),
    'sutter1848': dict(skin='#ECBC9C', hair='#6A5A4A', hair_hi='#9A8A7A', iris='#4A6A8A', female=False, long_hair=False, age=44,
                    top='#1E2A4A', top2='#F4F2EC', top_kind='coat1818', lips='#A8604E', blush='#E8907A', moustache=True),
    'miner1849': dict(skin='#E0A07A', hair='#6A4A2A', hair_hi='#9A7A50', iris='#5A6A4A', female=False, long_hair=False, age=26,
                    top='#C9302C', top2='#E8DCC0', top_kind='braces', lips='#A8604E', blush='#C87A5A', beard=True, hat_kind='flatcap', hat_col='#4A4038'),
    'bell1915': dict(skin='#ECBC9C', hair='#F0ECE4', hair_hi='#FFFFFF', iris='#4A5A6A', female=False, long_hair=False, age=67,
                    top='#2A2A30', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True, beard=True, full_hair=True),
    'watson1915': dict(skin='#ECBC9C', hair='#8A7A6A', hair_hi='#B8AA9A', iris='#4A5A6A', female=False, long_hair=False, age=60,
                    top='#4A4038', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True),
    'lineman1914': dict(skin='#D89A74', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=30,
                    top='#3A4A6A', top2='#E8DCC0', top_kind='workshirt', lips='#A8604E', blush='#C87A5A', moustache=True, hat_kind='flatcap', hat_col='#6A5A44'),
    'diplomat1967': dict(skin='#ECBC9C', hair='#8A7A6A', hair_hi='#B8AA9A', iris='#4A5A6A', female=False, long_hair=False, age=58,
                    top='#2A2E3A', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', glasses=True),
    'envoy1967': dict(skin='#C8906A', hair='#2A1E16', hair_hi='#5A4232', iris='#3A2A1A', female=False, long_hair=False, age=45,
                    top='#3A3A44', top2='#F4F2EC', top_kind='suit1903', lips='#9A5A48', blush='#C87A5A', moustache=True, full_hair=True),
    'esa_sci': dict(skin='#F0C4A4', hair='#8A5A3A', hair_hi='#B88A5A', iris='#4A6A8A', female=True, long_hair=True, age=38,
                    top='#1E3A6A', top2='#E8E8EC', top_kind='workshirt', lips='#B85A5A', blush='#E8907A'),
    'apl_eng': dict(skin='#8A5A3A', hair='#1A1210', hair_hi='#3A2A20', iris='#2A1A12', female=False, long_hair=False, age=41,
                    top='#2A2A30', top2='#E8E8EC', top_kind='tee', print=None, lips='#7A4A3A', blush='#A86A4A', glasses=True),
    'benz1886': dict(skin='#ECBC9C', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=41,
                    top='#2A2A30', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True, beard=True),
    'bertha1888': dict(skin='#F0C4A4', hair='#5A3A24', hair_hi='#8A6A4A', iris='#4A5A6A', female=True, long_hair=False, age=39,
                    top='#3A2A3A', top2='#7A4A6A', top_kind='shawl1892', lips='#B85A5A', blush='#E8907A', bun=True),
    'clerk1886': dict(skin='#ECBC9C', hair='#D8D4CC', hair_hi='#F4F0E8', iris='#4A5A6A', female=False, long_hair=False, age=60,
                    top='#1A1A1E', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E08A70', moustache=True, glasses=True),
    'ericsson1862': dict(skin='#ECBC9C', hair='#A89A8A', hair_hi='#D8CCBC', iris='#4A6A8A', female=False, long_hair=False, age=58,
                    top='#1A1E2A', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', beard=True, moustache=True),
    'sailor1862': dict(skin='#E0A07A', hair='#3A2A1E', hair_hi='#6A5240', iris='#4A5A6A', female=False, long_hair=False, age=24,
                    top='#1E2A4A', top2='#F4F2EC', top_kind='uniform', lips='#A8604E', blush='#E08A70', hat_kind='sailor', hat_col='#1E2A4A', band='#1E2A4A'),
    'critic1862': dict(skin='#ECBC9C', hair='#6A4A30', hair_hi='#9A7A5A', iris='#4A5A6A', female=False, long_hair=False, age=50,
                    top='#4A3A2A', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', moustache=True, hat_kind='bowler', hat_col='#2A2420'),
    'vanallen1958': dict(skin='#ECBC9C', hair='#3A2A1E', hair_hi='#6A5240', iris='#4A5A6A', female=False, long_hair=False, age=43,
                    top='#3A3A44', top2='#F4F2EC', top_kind='suit1903', lips='#A8604E', blush='#E8907A', glasses=True),
    'eng1958': dict(skin='#ECBC9C', hair='#5A4030', hair_hi='#8A6A50', iris='#4A5A6A', female=False, long_hair=False, age=32,
                    top='#E8E8EC', top2='#1A1A1E', top_kind='workshirt', lips='#A8604E', blush='#E08A70', glasses=True),
    'official1700': dict(skin='#E8C09A', hair='#141010', hair_hi='#3A2E2A', iris='#2A1A12', female=False, long_hair=False, age=45,
                    top='#2A3A5A', top2='#E8E0D0', top_kind='gown1610', lips='#A8604E', blush='#E8907A'),
    'dendro_now': dict(skin='#C88A64', hair='#2A1E18', hair_hi='#5A4A3A', iris='#3A2A1A', female=True, long_hair=True, age=40,
                    top='#3A6A4A', top2='#E8E8EC', top_kind='fleece', lips='#A85A5A', blush='#D8806A', glasses=True),
    'labsci': dict(skin='#EEC4A2', hair='#141010', hair_hi='#3A2E2A', iris='#2A1A12', female=True, long_hair=False, bun=True, age=38,
                   top='#F4F6F8', top2='#5A7AA0', top_kind='workshirt', lips='#B8605A', blush='#F09A88', glasses=True),
    'ironworker': dict(skin='#E0A07A', hair='#4A3424', hair_hi='#7A5A40', iris='#4A5A6A', female=False, long_hair=False, age=32,
                       top='#5A6A8A', top2='#3A3A44', top_kind='workshirt', lips='#A8604E', blush='#E08A70', stubble=True, hat_kind='hardhat', hat_col='#4A3E34'),
    'painter1937': dict(skin='#D89A74', hair='#2A1E18', hair_hi='#5A4030', iris='#3A2A1A', female=False, long_hair=False, age=40,
                       top='#E8E0D0', top2='#C8582A', top_kind='braces', lips='#A8604E', blush='#E08A70', moustache=True, hat_kind='flatcap', hat_col='#C8582A'),
    'girl1937': dict(skin='#F2C8A8', hair='#8A5A32', hair_hi='#B8844E', iris='#4A6A8A', female=True, long_hair=True, age=10,
                       top='#C9302C', top2='#F4F2EC', top_kind='school', lips='#C07060', blush='#F4907A', freckles=True),
    'sakha_kid': dict(skin='#DCA684', hair='#1A1210', hair_hi='#3E2E24', iris='#2A1A10', female=False, long_hair=False, age=9,
                  top='#E8C84A', top2='#C9302C', top_kind='padded', lips='#C07060', blush='#F4907A', hat_kind='ushanka'),
    'sakha_kid2': dict(skin='#DCA684', hair='#1A1210', hair_hi='#3E2E24', iris='#2A1A10', female=False, long_hair=False, age=9,
                  top='#F4F2EC', top2='#2E6AB0', top_kind='padded', lips='#C07060', blush='#F4907A', hat_kind='beanie', hat_col='#C9302C'),
    'sakha_kid3': dict(skin='#DCA684', hair='#1A1210', hair_hi='#3E2E24', iris='#2A1A10', female=True, long_hair=False, age=9,
                  top='#E8C84A', top2='#E8B83A', top_kind='padded', lips='#C07060', blush='#F4907A', hat_kind='foxhat', hat_col='#E8E0D4'),
}

class _NullLayer:
    def __getattr__(self, k): return lambda *a, **kw: None


def portrait(L, cx, cy, size, who='lucia', expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, cheeks=False,
             line=True, rng=None, extra=None):
    """cx, cy = centre of the head; size = head height in px."""
    rng = rng if rng is not None else np.random.default_rng(7)
    C = dict(CAST[who]); C.update(extra or {})
    u = size; f = -1 if flip else 1
    if C.get('age', 30) <= 12:   # child proportions: rounder, shorter face, shorter neck, narrower shoulders
        def _cw(x, y):
            if y < 0.32: return x * (1 + 0.07 * min(1, (0.32 - y) / 0.2)), -0.02 + y * 0.92
            return x * (1 - 0.2 * min(1, max(0, (y - 0.4) / 0.4))), 0.2744 + (y - 0.32) * 0.7
        P = lambda x, y: (cx + f * _cw(x, y)[0] * u, cy + _cw(x, y)[1] * u)
    else:
        P = lambda x, y: (cx + f * x * u, cy + y * u)
    PL = lambda pts: [P(x, y) for x, y in pts]
    SK = C['skin']; SKS = shade(SK, 0.3); SKD = shade(SK, 0.5); SKL = light(SK, 0.3)
    lt = (0.6 * f, -0.8)
    if mouth is None: mouth = 0.55 if expr == 'talk' else 0.0
    w = 0.012 * u   # base line weight

    # ---------------- hair, back mass ----------------
    if C['long_hair']:
        back = PL([(-0.42, -0.42), (-0.55, -0.05), (-0.6, 0.45), (-0.52, 0.95), (-0.25, 1.1), (0.05, 0.95), (0.1, 0.55), (0.32, 0.3), (0.4, -0.3), (0.1, -0.62), (-0.2, -0.6)])
        L.poly(back, shade(C['hair'], 0.1), grad=0.25, light=lt)
        L.poly(PL([(0.05, 0.2), (0.32, 0.25), (0.36, 0.62), (0.1, 0.7)]), shade(C['hair'], 0.3), grad=0.2, light=lt)   # hair behind the neck
        for k in range(14):
            t = k / 13; x0 = -0.5 + t * 0.45
            L.stroke(PL([(x0, -0.2), (x0 - 0.08, 0.35), (x0 - 0.02 + 0.05 * np.sin(k), 0.95)]), C['hair_hi'] if k % 3 == 0 else shade(C['hair'], 0.35), 0.008 * u, 0.003 * u, alpha=0.55)

    if C.get('hat_kind') == 'hood':   # hood shell behind the head
        HD = C['top']; hood = PL([(-0.62, 0.5), (-0.72, 0.0), (-0.62, -0.5), (-0.3, -0.8), (0.1, -0.86), (0.48, -0.7), (0.66, -0.3), (0.66, 0.2), (0.56, 0.6)])
        L.poly(hood, shade(HD, 0.15), grad=0.35, light=lt); L.poly(PL([(-0.5, 0.45), (-0.58, 0.0), (-0.48, -0.46), (-0.2, -0.7), (0.1, -0.74), (0.4, -0.6), (0.54, -0.26), (0.54, 0.2), (0.44, 0.52)]), shade(HD, 0.55), grad=0.2)   # dark hood interior
        for k in range(5): L.stroke(PL([(-0.62 + k * 0.05, -0.4 + k * 0.02), (-0.68 + k * 0.03, 0.0), (-0.6 + k * 0.03, 0.4)]), shade(HD, 0.35), 0.01 * u, alpha=0.45)   # hood folds
    # ---------------- neck ----------------
    neck = PL([(-0.24, 0.3), (0.2, 0.34), (0.24, 0.58), (0.4, 0.68), (-0.42, 0.68), (-0.27, 0.58)])
    L.poly(neck, SK, grad=0.3, light=lt, smooth=False)
    L.poly(PL([(-0.24, 0.3), (0.2, 0.36), (0.22, 0.46), (-0.25, 0.5)]), SKS, alpha=0.5, smooth=False)   # shadow under the jaw
    L.stroke(PL([(-0.04, 0.46), (0.08, 0.64)]), SKS, 0.01 * u, alpha=0.4)

    _L0 = L
    if C.get('no_bust'): L = _NullLayer()
    # ---------------- shoulders, torso, clothing ----------------
    sh = PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.55, 0.68), (-0.2, 0.6), (0.24, 0.6), (0.6, 0.66), (0.86, 0.76), (0.98, 0.95), (1.05, 1.55)])
    if C['top_kind'] in ('party', 'dress'):
        L.poly(sh, C['top'], grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.85, 0.95), (-0.45, 0.74), (-0.3, 1.0), (-0.4, 1.55)]), shade(C['top'], 0.3), alpha=0.6)   # far side in shadow
        for k in range(5): L.stroke(PL([(-0.2 + k * 0.18, 0.95), (-0.25 + k * 0.2, 1.25), (-0.2 + k * 0.22, 1.55)]), shade(C['top'], 0.35), 0.012 * u, 0.006 * u, alpha=0.5)   # drape folds
        for k in range(70 if C['top_kind'] == 'party' else 0):   # sequins catching the light
            sx, sy = rng.uniform(-0.8, 0.95), rng.uniform(0.8, 1.5)
            L.ellipse(*P(sx, sy), 0.008 * u, 0.008 * u, light(C['top'], 0.6) if sx > 0 else C['top2'], alpha=0.8)
        L.poly(PL([(-0.22, 0.68), (0.0, 0.92), (0.24, 0.68)]), SK, grad=0.2, light=lt)   # neckline
        if C['top_kind'] == 'party': L.stroke(PL([(-0.2, 0.74), (0.0, 0.9), (0.2, 0.74)]), '#E8C04A', 0.01 * u, alpha=0.9); L.ellipse(*P(0.0, 0.9), 0.02 * u, 0.025 * u, '#F2D870')   # thin gold chain
        else:
            L.poly(PL([(-0.24, 0.6), (0.24, 0.6), (0.22, 0.4), (-0.22, 0.38)]), C['top'], grad=0.3, light=lt, smooth=False); L.stroke(PL([(-0.22, 0.4), (0.22, 0.42)]), '#F2ECDC', w * 2.5)   # 1890s high collar with lace edge
            L.ellipse(*P(0.0, 0.66), 0.04 * u, 0.04 * u, '#C8A040'); L.ellipse(*P(0.01, 0.65), 0.012 * u, 0.012 * u, '#FFF2C0')   # cameo brooch
            for k in range(6): L.ellipse(*P(0.0, 0.8 + k * 0.12), 0.012 * u, 0.012 * u, shade(C['top'], 0.4))   # bodice buttons
    elif C['top_kind'] == 'uniform':
        J = C['top']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.3), alpha=0.5)
        for d in (-1, 1): L.poly(PL([(d * 0.02, 0.62), (d * 0.3, 0.58), (d * 0.36, 0.8), (d * 0.12, 0.86)]), light(J, 0.12), grad=0.3, light=lt); L.stroke(PL([(d * 0.02, 0.62), (d * 0.12, 0.86), (d * 0.36, 0.8)]), shade(J, 0.45), w * 0.9)   # collar points
        L.stroke(PL([(0.0, 0.66), (0.0, 1.55)]), shade(J, 0.4), w * 1.0); [L.ellipse(*P(0.035, 0.9 + k * 0.16), 0.016 * u, 0.016 * u, light(J, 0.3)) for k in range(4)]   # placket
        for d in (-1, 1):   # pockets with flaps
            px = d * 0.42; L.poly(PL([(px - 0.16, 1.0), (px + 0.16, 1.0), (px + 0.15, 1.3), (px - 0.15, 1.3)]), shade(J, 0.08), smooth=False); L.poly(PL([(px - 0.17, 0.96), (px + 0.17, 0.96), (px + 0.15, 1.06), (px, 1.09), (px - 0.15, 1.06)]), light(J, 0.08), smooth=False); L.stroke(PL([(px - 0.17, 1.065), (px, 1.095), (px + 0.17, 1.065)]), shade(J, 0.45), w * 0.7)
        L.poly(PL([(-0.46, 0.84), (-0.38, 0.82), (-0.36, 0.94), (-0.42, 0.98), (-0.48, 0.94)]), '#C8A040', grad=0.4, light=lt)   # badge
        L.poly(PL([(0.3, 0.84), (0.56, 0.84), (0.56, 0.9), (0.3, 0.9)]), '#2A2A2A', smooth=False)   # name tag
        L.poly(ell_pts(*P(-0.82, 0.95), 0.08 * u, 0.1 * u, 0, 14), '#3A5A3A', grad=0.3); L.poly(ell_pts(*P(-0.82, 0.95), 0.05 * u, 0.065 * u, 0, 12), '#E8C870')   # shoulder patch
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V
        for k in range(4): L.stroke(PL([(0.5 + k * 0.08, 1.15), (0.55 + k * 0.09, 1.55)]), shade(J, 0.3), w * 0.8, alpha=0.5)   # fabric folds
    elif C['top_kind'] == 'parka':
        J = C['top']; L.poly(sh, J, grad=0.4, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.35), alpha=0.55)   # far side
        for k in range(5): L.stroke(PL([(-0.92, 0.9 + k * 0.15), (-0.2, 0.95 + k * 0.15), (0.4, 0.94 + k * 0.15), (1.0, 0.9 + k * 0.15)]), shade(J, 0.4), 0.012 * u, 0.006 * u, alpha=0.55)   # baffle seams
        for k in range(5): L.stroke(PL([(-0.85, 0.97 + k * 0.15), (0.98, 0.97 + k * 0.15)]), light(J, 0.25), 0.04 * u, alpha=0.2)   # puffed baffles catch light
        L.stroke(PL([(0.06, 0.64), (0.1, 1.0), (0.08, 1.55)]), '#2A2A2E', 0.03 * u); L.stroke(PL([(0.06, 0.64), (0.1, 1.0), (0.08, 1.55)]), '#C8C8C8', 0.008 * u, alpha=0.8)   # zip with metal teeth
        L.poly(PL([(0.02, 0.64), (0.08, 0.64), (0.1, 0.74), (0.04, 0.76)]), '#C8C8CC', grad=0.4, light=lt)   # zip pull
        L.stroke(PL([(-0.92, 1.32), (-0.3, 1.36)]), '#E8E8D8', 0.04 * u, alpha=0.9); L.stroke(PL([(0.3, 1.36), (1.02, 1.32)]), '#F4F4E4', 0.04 * u, alpha=0.95)   # reflective band
        if C.get('patch', 'no') == 'no':
            L.poly(PL([(0.42, 0.9), (0.72, 0.9), (0.72, 1.06), (0.42, 1.06)]), '#2E3A5A', smooth=False); L.poly(PL([(0.45, 0.93), (0.55, 0.93), (0.55, 1.03), (0.45, 1.03)]), '#BA0C2F', smooth=False); L.stroke(PL([(0.48, 0.93), (0.48, 1.03)]), '#FFFFFF', 0.022 * u); L.stroke(PL([(0.45, 0.98), (0.55, 0.98)]), '#FFFFFF', 0.022 * u); L.stroke(PL([(0.48, 0.93), (0.48, 1.03)]), '#00205B', 0.01 * u); L.stroke(PL([(0.45, 0.98), (0.55, 0.98)]), '#00205B', 0.01 * u)   # Norwegian flag patch
        for k in range(3): L.stroke(PL([(0.58, 0.95 + k * 0.035), (0.69, 0.95 + k * 0.035)]), '#DDE2EE', 0.006 * u, alpha=0.8)   # embroidered name
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.55), 0.016 * u, 0.006 * u, alpha=0.75)   # rim light
        L.poly(PL([(-0.3, 0.6), (0.3, 0.6), (0.34, 0.72), (0.0, 0.8), (-0.34, 0.72)]), C['top2'], grad=0.3, light=lt)   # fleece collar
    elif C['top_kind'] == 'hide':   # Neolithic: wool tunic under a fur-edged hide cloak, bone pin, stone-bead necklace
        T = C['top2']; L.poly(sh, T, grad=0.35, light=lt)
        for k in range(120): wx, wy = rng.uniform(-0.3, 0.3), rng.uniform(0.8, 1.5); L.stroke([P(wx, wy), P(wx + 0.03, wy + 0.01)], rng.choice([light(T, 0.2), shade(T, 0.25)]), 0.008 * u, alpha=0.45)   # coarse weave
        H = C['top']; cl = PL([(-0.98, 1.55), (-0.95, 0.95), (-0.75, 0.74), (-0.3, 0.66), (-0.05, 0.9), (-0.25, 1.55)]); L.poly(cl, H, grad=0.4, light=lt)
        cr = PL([(1.05, 1.55), (1.0, 0.95), (0.8, 0.74), (0.35, 0.66), (0.2, 0.92), (0.35, 1.55)]); L.poly(cr, light(H, 0.1), grad=0.4, light=lt)
        for edge in (((-0.95, 0.95), (-0.75, 0.74), (-0.3, 0.66), (-0.05, 0.9)), ((1.0, 0.95), (0.8, 0.74), (0.35, 0.66), (0.2, 0.92))):   # fur trim along the cloak edge
            L.stroke(PL(list(edge)), '#9A8468', 0.08 * u, alpha=0.9)   # fur band
            for k in range(70):
                t = k / 69 * (len(edge) - 1); i = min(int(t), len(edge) - 2); f = t - i; ex = edge[i][0] + (edge[i + 1][0] - edge[i][0]) * f; ey = edge[i][1] + (edge[i + 1][1] - edge[i][1]) * f
                L.stroke([P(ex + rng.uniform(-0.02, 0.02), ey + 0.03), P(ex + rng.uniform(-0.04, 0.04), ey - 0.035)], rng.choice(['#C8B494', '#8A7458', '#E2D4B8', '#B09A7A']), 0.035 * u, 0.012 * u, alpha=0.8)
        for k in range(5): L.stroke(PL([(0.5 + k * 0.1, 0.95), (0.55 + k * 0.1, 1.5)]), shade(H, 0.35), 0.012 * u, alpha=0.5)   # hide folds
        L.stroke(PL([(0.1, 0.86), (0.36, 0.8)]), '#EDE4D0', 0.025 * u, 0.01 * u); L.ellipse(*P(0.1, 0.86), 0.02 * u, 0.02 * u, '#EDE4D0')   # bone pin
        for k in range(9): a = 0.2 + k * 0.33; L.ellipse(*P(-0.28 + k * 0.07, 0.72 + 0.1 * np.sin(k * 0.39)), 0.022 * u, 0.02 * u, ['#5A5048', '#8A3A2A', '#D8D0C0'][k % 3], grad=0.3, light=lt)   # bead necklace
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(H, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
    elif C['top_kind'] == 'fleece':   # modern guide: zipped fleece with yoke and logo, lanyard
        J = C['top']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.3), alpha=0.5)
        L.poly(PL([(-0.9, 0.95), (-0.5, 0.72), (0.6, 0.7), (0.98, 0.95), (1.0, 1.05), (-0.92, 1.05)]), shade(J, 0.15), alpha=0.7); L.stroke(PL([(-0.92, 1.05), (1.0, 1.05)]), light(J, 0.3), 0.01 * u, alpha=0.6)   # yoke
        for k in range(200): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.005 * u, 0.005 * u, light(J, 0.25), alpha=0.3)   # pile texture
        L.poly(PL([(-0.2, 0.62), (0.22, 0.62), (0.28, 0.78), (0.0, 0.84), (-0.26, 0.78)]), shade(J, 0.1), grad=0.3, light=lt); L.stroke(PL([(0.0, 0.66), (0.02, 1.55)]), '#2A2A2A', 0.02 * u)   # zip collar
        L.ellipse(*P(0.55, 0.95), 0.06 * u, 0.06 * u, C['top2'], grad=0.3, light=lt); L.stroke(PL([(0.51, 0.95), (0.59, 0.95)]), J, 0.01 * u)   # logo
        L.stroke(PL([(-0.2, 0.7), (-0.15, 1.2), (0.0, 1.35)]), '#3A6AB0', 0.02 * u); L.rect(*P(-0.06, 1.3), *P(0.12, 1.5), '#F2F2EA', rough=0)   # lanyard + badge
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V
    elif C['top_kind'] == 'cassock':   # 1818 priest: black cassock, row of small buttons, white collar band, pectoral cross
        J = C['top']; L.poly(sh, J, grad=0.4, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.4), alpha=0.6)
        for k in range(7): L.stroke(PL([(-0.7 + k * 0.25, 0.85 + 0.02 * k), (-0.72 + k * 0.26, 1.55)]), light(J, 0.12), 0.012 * u, 0.004 * u, alpha=0.22)   # long folds catching candlelight
        for k in range(10): L.ellipse(*P(0.03, 0.82 + k * 0.075), 0.014 * u, 0.014 * u, shade(J, 0.5)); L.ellipse(*P(0.035, 0.815 + k * 0.075), 0.005 * u, 0.005 * u, light(J, 0.5))   # cassock buttons
        L.stroke(PL([(0.0, 0.72), (0.02, 1.55)]), shade(J, 0.6), 0.008 * u, alpha=0.8)
        for k in range(120): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.004 * u, 0.004 * u, light(J, 0.2), alpha=0.25)   # wool weave
        L.poly(PL([(-0.3, 0.62), (0.32, 0.62), (0.3, 0.74), (-0.28, 0.74)]), C['top2'], grad=0.3, light=lt, smooth=False)   # white collar band
        L.poly(PL([(-0.06, 0.74), (0.06, 0.74), (0.08, 0.92), (-0.08, 0.92)]), C['top2'], grad=0.2, light=lt, smooth=False); L.stroke(PL([(0.0, 0.75), (0.0, 0.91)]), shade(C['top2'], 0.3), 0.005 * u)   # bands (Beffchen)
        L.stroke(PL([(-0.32, 0.62), (-0.05, 0.85), (0.0, 1.1)]), '#8A6A2A', 0.006 * u, alpha=0.8); L.stroke(PL([(0.34, 0.62), (0.05, 0.85), (0.0, 1.1)]), '#8A6A2A', 0.006 * u, alpha=0.8)   # cord
        L.stroke(PL([(0.0, 1.08), (0.0, 1.28)]), '#C8A24A', 0.022 * u); L.stroke(PL([(-0.07, 1.14), (0.07, 1.14)]), '#C8A24A', 0.022 * u); L.stroke(PL([(0.01, 1.09), (0.01, 1.2)]), '#F2E2A0', 0.006 * u, alpha=0.8)   # brass cross
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), '#E8A860', 0.014 * u, 0.006 * u, alpha=0.6)   # warm candle rim
    elif C['top_kind'] == 'gown1610':   # Padua professor, 1610: black scholar's gown over a dark doublet, wide white falling collar
        J = C['top']; L.poly(sh, J, grad=0.4, light=lt)
        for d in (-1, 1): L.poly(PL([(d * 0.95, 1.55), (d * 0.9, 0.95), (d * 0.6, 0.72), (d * 0.38, 0.8), (d * 0.42, 1.55)]), shade(J, 0.25) if d < 0 else light(J, 0.08), grad=0.35, light=lt)   # gown fronts
        for k in range(6): L.stroke([P(-0.8 + k * 0.08, 1.0), P(-0.84 + k * 0.08, 1.55)], shade(J, 0.4), 0.008 * u, alpha=0.5)   # gown folds
        L.poly(PL([(-0.38, 0.78), (0.38, 0.78), (0.42, 1.55), (-0.42, 1.55)]), C['top2'], grad=0.35, light=lt)   # doublet
        for k in range(7): L.ellipse(*P(0.0, 0.92 + k * 0.09), 0.016 * u, 0.016 * u, '#5A4A3A'); L.ellipse(*P(0.004, 0.915 + k * 0.09), 0.005 * u, 0.005 * u, '#9A8A7A')
        L.poly(PL([(-0.5, 0.66), (0.5, 0.66), (0.56, 0.8), (0.2, 0.92), (0.0, 0.86), (-0.2, 0.92), (-0.56, 0.8)]), '#F4F0E6', grad=0.25, light=lt)   # falling band collar
        L.stroke([P(0.0, 0.7), P(0.0, 0.86)], '#C8C4BA', 0.006 * u); [L.stroke([P(d * 0.2, 0.7), P(d * 0.4, 0.82)], '#D8D4CA', 0.005 * u, alpha=0.7) for d in (-1, 1)]
    elif C['top_kind'] == 'coat1818':   # Biedermeier organist: dark tailcoat with rolled lapels, waistcoat, high shirt collar, black stock
        J = C['top']; L.poly(sh, J, grad=0.4, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.35), alpha=0.55)
        L.poly(PL([(-0.3, 0.7), (0.32, 0.7), (0.26, 1.55), (-0.24, 1.55)]), C['top2'], grad=0.35, light=lt)   # waistcoat
        for k in range(5): L.ellipse(*P(0.02, 0.95 + k * 0.12), 0.018 * u, 0.018 * u, '#C8A24A'); L.ellipse(*P(0.025, 0.945 + k * 0.12), 0.006 * u, 0.006 * u, '#F2E2A0')
        for k in range(60): L.ellipse(*P(rng.uniform(-0.25, 0.25), rng.uniform(0.75, 1.5)), 0.004 * u, 0.004 * u, light(C['top2'], 0.3), alpha=0.35)   # brocade fleck
        for d in (-1, 1):   # rolled lapels with notch
            lap = PL([(d * 0.3, 0.68), (d * 0.62, 0.74), (d * 0.5, 0.95), (d * 0.58, 1.0), (d * 0.3, 1.45), (d * 0.24, 1.1)])
            L.poly(lap, light(J, 0.1) if d > 0 else shade(J, 0.15), grad=0.35, light=lt); L.stroke([P(d * 0.62, 0.74), P(d * 0.5, 0.95), P(d * 0.58, 1.0)], light(J, 0.35), 0.008 * u, alpha=0.7)
        L.poly(PL([(-0.32, 0.56), (-0.12, 0.62), (-0.22, 0.42)]), '#F4F0E6', grad=0.2, light=lt, smooth=False); L.poly(PL([(0.32, 0.56), (0.12, 0.62), (0.22, 0.42)]), '#F4F0E6', grad=0.2, light=lt, smooth=False)   # high collar points
        L.poly(PL([(-0.28, 0.6), (0.28, 0.6), (0.24, 0.72), (-0.24, 0.72)]), '#141418', grad=0.3, light=lt); L.poly(PL([(-0.1, 0.72), (0.1, 0.72), (0.06, 0.86), (-0.06, 0.86)]), '#1E1E24')   # black stock + knot
        L.poly(PL([(-0.1, 0.86), (0.1, 0.86), (0.14, 1.0), (0.0, 0.94), (-0.14, 1.0)]), '#F4F0E6', grad=0.2)   # shirt frill
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), '#E8A860', 0.014 * u, 0.006 * u, alpha=0.6)   # warm candle rim
    elif C['top_kind'] == 'tee':   # holiday T-shirt: soft cotton folds, ribbed neck, a small printed dolphin
        J = C['top']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.25), alpha=0.5)
        for k in range(5): L.stroke(PL([(-0.6 + k * 0.3, 0.8), (-0.65 + k * 0.32, 1.2), (-0.6 + k * 0.3, 1.55)]), shade(J, 0.18), 0.012 * u, 0.004 * u, alpha=0.4)   # cotton folds
        L.poly(PL([(-0.28, 0.62), (0.0, 0.84), (0.3, 0.62), (0.24, 0.6), (0.0, 0.76), (-0.22, 0.6)]), shade(J, 0.2), grad=0.2, light=lt)   # ribbed crew neck
        if 'print' not in C:
            dx, dy = 0.35, 1.15; L.poly(PL([(dx - 0.18, dy), (dx - 0.05, dy - 0.08), (dx + 0.14, dy - 0.04), (dx + 0.2, dy + 0.04), (dx + 0.05, dy + 0.06), (dx - 0.1, dy + 0.04)]), C['top2'], grad=0.2, light=lt); L.poly(PL([(dx - 0.02, dy - 0.07), (dx + 0.04, dy - 0.16), (dx + 0.06, dy - 0.05)]), C['top2'])   # dolphin print
        for k in range(160): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.004 * u, 0.004 * u, light(J, 0.2), alpha=0.25)   # jersey weave
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V   # sun rim
    elif C['top_kind'] == 'school':   # UK school: white polo collar under a navy V-neck jumper with a crest
        J = C['top2']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.3), alpha=0.5)
        L.poly(PL([(-0.3, 0.64), (0.0, 1.05), (0.32, 0.64)]), C['top'], grad=0.25, light=lt, smooth=False)   # polo in the V
        for d in (-1, 1): L.poly(PL([(d * 0.02, 0.64), (d * 0.3, 0.6), (d * 0.34, 0.76), (d * 0.1, 0.8)]), C['top'], grad=0.3, light=lt); L.stroke(PL([(d * 0.02, 0.64), (d * 0.1, 0.8), (d * 0.34, 0.76)]), shade(C['top'], 0.3), w * 0.8)   # collar points
        L.stroke(PL([(-0.32, 0.64), (0.0, 1.06), (0.34, 0.64)]), light(J, 0.25), 0.03 * u, alpha=0.8)   # ribbed V edge
        for k in range(9): L.stroke(PL([(-0.85 + k * 0.2, 1.45), (-0.85 + k * 0.2, 1.55)]), shade(J, 0.3), 0.008 * u, alpha=0.5)   # waist rib
        L.poly(PL([(0.38, 0.92), (0.58, 0.92), (0.58, 1.08), (0.48, 1.16), (0.38, 1.08)]), '#C8A040', grad=0.3, light=lt); L.poly(PL([(0.42, 0.95), (0.54, 0.95), (0.54, 1.06), (0.48, 1.11), (0.42, 1.06)]), '#2E5A3A')   # crest
        for k in range(160): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.004 * u, 0.004 * u, light(J, 0.2), alpha=0.3)   # knit
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V
    elif C['top_kind'] == 'suit1903':   # 1903: dark wool three-piece suit, stiff high white collar, dark tie, waistcoat
        J = C['top']; L.poly(sh, J, grad=0.4, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.35), alpha=0.55)
        L.poly(PL([(-0.32, 0.72), (0.34, 0.72), (0.28, 1.55), (-0.26, 1.55)]), light(J, 0.06), grad=0.35, light=lt)   # waistcoat
        for k in range(5): L.ellipse(*P(0.02, 1.0 + k * 0.11), 0.014 * u, 0.014 * u, shade(J, 0.5))
        L.stroke(PL([(0.1, 1.2), (0.3, 1.26), (0.32, 1.3)]), '#C8A24A', 0.006 * u, alpha=0.9)   # watch chain
        for d in (-1, 1):
            lap = PL([(d * 0.3, 0.7), (d * 0.6, 0.76), (d * 0.48, 0.96), (d * 0.56, 1.0), (d * 0.32, 1.42), (d * 0.24, 1.0)])
            L.poly(lap, light(J, 0.1) if d > 0 else shade(J, 0.15), grad=0.35, light=lt); L.stroke([P(d * 0.6, 0.76), P(d * 0.48, 0.96), P(d * 0.56, 1.0)], light(J, 0.3), 0.007 * u, alpha=0.7)
        L.poly(PL([(-0.26, 0.42), (0.26, 0.44), (0.27, 0.66), (-0.27, 0.64)]), C['top2'], grad=0.25, light=lt, smooth=False)   # stiff high collar
        L.stroke(PL([(-0.26, 0.64), (0.0, 0.7), (0.27, 0.66)]), shade(C['top2'], 0.25), 0.006 * u)
        L.poly(PL([(-0.1, 0.66), (0.1, 0.66), (0.06, 0.74), (-0.06, 0.74)]), '#1E1E24'); L.poly(PL([(-0.06, 0.74), (0.06, 0.74), (0.09, 1.0), (0.0, 1.06), (-0.09, 1.0)]), '#26242C', grad=0.3, light=lt)   # tie knot + tie
        for k in range(150): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.004 * u, 0.004 * u, light(J, 0.18), alpha=0.25)   # wool tweed fleck
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.45), 0.014 * u, 0.006 * u, alpha=0.6)
    elif C['top_kind'] == 'workshirt':   # outback opal miner: sun-faded blue work shirt, open collar, chest pockets, dust and sweat marks
        J = C['top']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.3), alpha=0.5)
        L.poly(PL([(-0.22, 0.62), (0.0, 0.98), (0.24, 0.62)]), SK, grad=0.25, light=lt, smooth=False); L.poly(PL([(-0.12, 0.66), (0.0, 0.9), (0.12, 0.66)]), SKS, alpha=0.35, smooth=False)   # open neck
        for d in (-1, 1): L.poly(PL([(d * 0.04, 0.9), (d * 0.24, 0.6), (d * 0.42, 0.66), (d * 0.3, 0.86), (d * 0.12, 0.98)]), light(J, 0.14), grad=0.3, light=lt); L.stroke(PL([(d * 0.24, 0.6), (d * 0.42, 0.66), (d * 0.3, 0.86)]), shade(J, 0.45), w * 0.9)   # open collar
        L.stroke(PL([(0.0, 0.98), (0.0, 1.55)]), shade(J, 0.4), w * 1.0); [L.ellipse(*P(0.035, 1.05 + k * 0.16), 0.016 * u, 0.016 * u, '#E8E2D4') for k in range(3)]   # placket
        for d in (-1, 1):
            px = d * 0.42; L.poly(PL([(px - 0.17, 1.02), (px + 0.17, 1.02), (px + 0.16, 1.32), (px - 0.16, 1.32)]), shade(J, 0.06), smooth=False); L.poly(PL([(px - 0.18, 0.98), (px + 0.18, 0.98), (px + 0.16, 1.08), (px - 0.16, 1.08)]), light(J, 0.1), smooth=False); L.stroke(PL([(px - 0.18, 1.08), (px + 0.18, 1.08)]), shade(J, 0.45), w * 0.7)
        L.stroke(PL([(0.28, 1.0), (0.3, 1.16)]), '#2A2A2E', w * 1.6)   # pencil in the pocket
        for k in range(5): L.stroke(PL([(-0.7 + k * 0.32, 1.1), (-0.72 + k * 0.33, 1.55)]), shade(J, 0.22), w * 0.8, alpha=0.45)   # folds
        for k in range(220): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.004 * u, 0.004 * u, '#C89A6A' if k % 3 else light(J, 0.3), alpha=0.3)   # red dust and fading
        L.poly(ell_pts(*P(-0.5, 0.82), 0.22 * u, 0.1 * u, 0.3, 14), shade(J, 0.2), alpha=0.35)   # sweat patch
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V
    elif C['top_kind'] == 'shawl1892':   # 1892 Irish girl: high-collared cotton blouse under a crossed knitted wool shawl with fringe, brooch
        J = C['top']; SH = C['top2']
        L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.2, 0.58), (0.0, 0.66), (0.22, 0.58), (0.22, 0.7), (0.0, 0.78), (-0.2, 0.7)]), light(J, 0.15), grad=0.2, light=lt)   # stand collar
        for k in range(4): L.stroke(PL([(-0.18 + k * 0.12, 0.72), (-0.2 + k * 0.12, 0.66)]), shade(J, 0.2), w * 0.5, alpha=0.6)   # collar tucks
        L.ellipse(*P(0.0, 0.76), 0.04 * u, 0.035 * u, '#C8A040'); L.ellipse(*P(0.0, 0.76), 0.02 * u, 0.018 * u, '#2E6A5A')   # brooch
        for d in (-1, 1):   # shawl wings crossing over the chest
            wing = PL([(d * 0.95, 0.85), (d * 0.6, 0.66), (d * 0.22, 0.76), (-d * 0.12, 1.3), (-d * 0.2, 1.6), (d * 0.95, 1.6)])
            L.poly(wing, SH if d < 0 else shade(SH, 0.08), grad=0.35, light=lt)
            for k in range(9): L.stroke(PL([(d * (0.25 + k * 0.08), 0.8 + k * 0.02), (d * (0.1 + k * 0.08) - d * 0.1, 1.55)]), shade(SH, 0.25), 0.01 * u, alpha=0.45)   # knit ribs
            for k in range(70): L.ellipse(*P(d * rng.uniform(0.15, 0.9), rng.uniform(0.8, 1.55)), 0.005 * u, 0.005 * u, light(SH, 0.25) if k % 2 else shade(SH, 0.3), alpha=0.4)   # wool texture
            if line: outline(L, wing, w * 1.1, alpha=0.5, closed=False)
        for k in range(14): x0 = -0.25 + k * 0.035; L.stroke(PL([(x0, 1.3 + 0.1 * (k / 14)), (x0 - 0.01, 1.42 + 0.1 * (k / 14))]), shade(SH, 0.2), w * 0.6, alpha=0.8)   # fringe
    elif C['top_kind'] == 'braces':   # 1915 outback boy: collarless cream cotton shirt, brown braces, patched
        J = C['top']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.28), alpha=0.5)
        L.poly(PL([(-0.24, 0.6), (0.0, 0.7), (0.26, 0.6), (0.24, 0.66), (0.0, 0.76), (-0.22, 0.66)]), shade(J, 0.15), grad=0.2, light=lt)   # grandad neckband
        L.stroke(PL([(0.0, 0.72), (0.0, 1.05)]), shade(J, 0.35), w * 0.9); [L.ellipse(*P(0.03, 0.8 + k * 0.1), 0.014 * u, 0.014 * u, '#B8A888') for k in range(3)]
        for d in (-1, 1): L.stroke(PL([(d * 0.46, 0.7), (d * 0.42, 1.1), (d * 0.38, 1.55)]), C['top2'], 0.07 * u, 0.06 * u); L.stroke(PL([(d * 0.48, 0.72), (d * 0.44, 1.1), (d * 0.4, 1.55)]), light(C['top2'], 0.3), 0.012 * u, alpha=0.6); L.rect(*P(d * 0.42 - 0.04, 1.32), *P(d * 0.42 + 0.04, 1.38), '#B8A060', rough=0)   # braces with buckles
        L.poly(PL([(-0.75, 1.2), (-0.55, 1.18), (-0.54, 1.36), (-0.74, 1.38)]), shade(J, 0.1), smooth=False); [L.stroke(PL([(-0.75 + k * 0.05, 1.18), (-0.74 + k * 0.05, 1.22)]), shade(J, 0.4), w * 0.5) for k in range(5)]   # darned patch
        for k in range(5): L.stroke(PL([(-0.6 + k * 0.3, 0.8), (-0.65 + k * 0.32, 1.2), (-0.6 + k * 0.3, 1.55)]), shade(J, 0.2), 0.012 * u, 0.004 * u, alpha=0.4)
        for k in range(200): L.ellipse(*P(rng.uniform(-0.9, 1.0), rng.uniform(0.75, 1.55)), 0.004 * u, 0.004 * u, '#C8946A', alpha=0.28)   # red dust
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V
    elif C['top_kind'] == 'padded':
        J = C['top2']; L.poly(sh, J, grad=0.35, light=lt)
        L.poly(PL([(-0.95, 1.55), (-0.92, 1.0), (-0.82, 0.8), (-0.5, 0.7), (-0.35, 1.0), (-0.45, 1.55)]), shade(J, 0.3), alpha=0.55)
        for k in range(6): L.stroke(PL([(-0.92, 0.82 + k * 0.13), (-0.3, 0.86 + k * 0.13), (0.3, 0.86 + k * 0.13), (1.0, 0.84 + k * 0.13)]), shade(J, 0.35), 0.014 * u, 0.008 * u, alpha=0.6)   # quilting seams
        for k in range(6): L.stroke(PL([(-0.9, 0.88 + k * 0.13), (1.0, 0.9 + k * 0.13)]), light(J, 0.18), 0.03 * u, alpha=0.25)   # puffed channels catching light
        L.stroke(PL([(0.12, 0.62), (0.16, 1.0), (0.14, 1.55)]), shade(J, 0.5), 0.016 * u); [L.ellipse(*P(0.2, 0.75 + k * 0.17), 0.02 * u, 0.02 * u, '#2A2A26') for k in range(5)]   # placket and buttons
        L.poly(PL([(-0.42, 0.62), (-0.1, 0.58), (0.0, 0.8), (0.3, 0.58), (0.5, 0.64), (0.25, 0.9), (0.0, 0.95), (-0.3, 0.86)]), '#6A5442', grad=0.25, light=lt)   # sheepskin collar
        for k in range(30): L.stroke([P(rng.uniform(-0.4, 0.45), rng.uniform(0.6, 0.9)), P(rng.uniform(-0.4, 0.45), rng.uniform(0.6, 0.9))], '#8A7460', 0.004 * u, alpha=0.5)
        L.stroke(PL([(0.6, 0.66), (0.92, 0.85), (1.02, 1.4)]), light(J, 0.5), 0.014 * u, 0.006 * u, alpha=0.7)
        if C.get('hat_kind') == 'sailor':   # navy square flap collar over the jumper, three white tapes, black neckerchief
            NV = C.get('top2', '#1E2A4A')
            for d in (-1, 1):
                pts = PL([(d * 0.24, 0.6), (d * 0.78, 0.74), (d * 0.86, 1.12), (d * 0.1, 1.3), (d * 0.02, 0.7)])
                L.poly(pts, NV, grad=0.3, light=lt, smooth=False)
                for k in range(3): L.stroke(PL([(d * (0.76 - k * 0.05), 0.8 + k * 0.03), (d * (0.82 - k * 0.05), 1.08 - k * 0.03), (d * (0.16 + k * 0.03), 1.24 - k * 0.05)]), '#F4F2EC', w * 0.9, alpha=0.9)
            L.poly(PL([(-0.12, 1.1), (0.12, 1.1), (0.06, 1.55), (-0.06, 1.55)]), '#121214', grad=0.3, light=lt); L.poly(ell_pts(*P(0.0, 1.12), 0.09 * u, 0.06 * u, 0, 10), '#2A2A30', grad=0.3, light=lt)
            L.poly(PL([(-0.16, 0.66), (0.16, 0.66), (0.0, 1.0)]), '#F4F2EC', grad=0.2, light=lt)   # white jumper V
        L.poly(PL([(0.48, 0.95), (0.7, 0.95), (0.7, 1.12), (0.48, 1.12)]), shade(J, 0.2), smooth=False); L.ellipse(*P(0.59, 1.03), 0.03 * u, 0.03 * u, '#C9302C')   # chest pocket, red star pin
    else:
        L.poly(sh, C['top'], grad=0.3, light=lt)   # shirt
        v1 = PL([(-0.95, 1.55), (-0.88, 0.98), (-0.5, 0.8), (-0.2, 0.95), (-0.12, 1.55)]); v2 = PL([(0.12, 1.55), (0.2, 0.95), (0.55, 0.8), (0.98, 1.0), (1.05, 1.55)])
        L.poly(v1, shade(C['top2'], 0.15), grad=0.25, light=lt); L.poly(v2, C['top2'], grad=0.3, light=lt)
        L.stroke(PL([(0.2, 0.95), (0.13, 1.55)]), light(C['top2'], 0.4), 0.01 * u, alpha=0.8)
        for k in range(4): L.ellipse(*P(0.17, 1.08 + k * 0.13), 0.022 * u, 0.022 * u, '#B8963A'); L.ellipse(*P(0.175, 1.075 + k * 0.13), 0.008 * u, 0.008 * u, '#F2E2A0')
        for k in range(50): L.ellipse(*P(rng.uniform(-0.85, 1.0), rng.uniform(0.9, 1.5)), 0.004 * u, 0.004 * u, light(C['top2'], 0.25), alpha=0.35)   # wool fleck
        L.stroke(PL([(0.6, 0.85), (0.95, 1.05), (1.02, 1.5)]), light(C['top2'], 0.55), 0.014 * u, 0.006 * u, alpha=0.7)   # sun rim
        L.poly(PL([(-0.22, 0.66), (0.0, 0.98), (0.22, 0.66), (0.12, 0.62), (0.0, 0.8), (-0.12, 0.62)]), C['top'], grad=0.2, light=lt)   # open collar
        L.poly(PL([(-0.12, 0.66), (0.0, 0.86), (0.12, 0.66)]), SKS)
    if C.get('print'):   # Samoan floral print (puletasi / aloha shirt): frangipani and hibiscus motifs, leaf sprays
        pc = C['print']
        for k in range(22):
            fx, fy = rng.uniform(-0.8, 0.85), rng.uniform(0.98, 1.52); r = rng.uniform(0.05, 0.09); a0 = rng.uniform(0, 6.3)
            for j in range(2): L.stroke([P(fx, fy), P(fx + np.cos(a0 + 2 + j) * r * 1.6, fy + np.sin(a0 + 2 + j) * r * 1.2)], shade(pc[1], 0.1), r * u * 0.5, r * u * 0.1, alpha=0.8)   # leaves
            for j in range(5): a = a0 + j * 1.2566; L.poly(ell_pts(*P(fx + np.cos(a) * r * 0.6, fy + np.sin(a) * r * 0.6), r * u * 0.45, r * u * 0.28, a, 10), pc[0], grad=0.3, light=lt)
            L.ellipse(*P(fx, fy), r * u * 0.18, r * u * 0.18, '#F2D060')
    for d in (-1, 1): L.stroke(PL([(d * 0.62, 0.9), (d * 0.66, 1.2), (d * 0.64, 1.55)]), shade(C['top'] if C['top_kind'] in ('party', 'cassock', 'coat1818', 'tee', 'suit1903') else C['top2'], 0.4), w * 1.4, w * 0.6, alpha=0.6)   # arm against the body
    if line: outline(L, sh, w * 1.3, alpha=0.55, closed=False)
    L = _L0

    # ---------------- head: cranium + jaw ----------------
    fem = C['female']
    jaw_y = 0.42 if fem else 0.46
    head = PL([(-0.36, -0.42), (-0.12, -0.58), (0.16, -0.58), (0.34, -0.44), (0.42, -0.2), (0.44, -0.04), (0.5, 0.08), (0.45, 0.14),
               (0.44, 0.22), (0.38 if fem else 0.4, 0.34), (0.26, jaw_y), (0.12, jaw_y + 0.02), (-0.08, 0.38), (-0.3, 0.24), (-0.42, 0.0), (-0.42, -0.22)])
    if cheeks: head = PL([(-0.36, -0.42), (-0.12, -0.58), (0.16, -0.58), (0.34, -0.44), (0.42, -0.2), (0.44, -0.04), (0.5, 0.08), (0.5, 0.16),
                          (0.54, 0.24), (0.48, 0.36), (0.3, jaw_y + 0.02), (0.12, jaw_y + 0.04), (-0.08, 0.4), (-0.3, 0.26), (-0.42, 0.0), (-0.42, -0.22)])
    L.poly(head, SK, grad=0.3, light=lt)
    L.stroke(PL([(-0.36, -0.42), (-0.42, -0.1), (-0.36, 0.16), (-0.22, 0.32), (-0.04, 0.4)]), SKS, 0.09 * u, 0.05 * u, alpha=0.3)   # soft core shadow on the turning side
    L.poly(PL([(-0.42, -0.1), (-0.3, 0.24), (-0.08, 0.38), (0.12, jaw_y + 0.02), (0.1, 0.3), (-0.05, 0.12), (-0.2, -0.05)]), SKS, alpha=0.1)   # far-side plane in shadow
    L.poly(PL([(0.05, 0.36), (0.26, jaw_y - 0.02), (0.12, jaw_y + 0.02), (-0.02, 0.4)]), SKS, alpha=0.2)   # under-chin
    L.poly(PL([(0.12, -0.02), (0.34, -0.04), (0.36, 0.1), (0.2, 0.12)]), SKL, alpha=0.18)   # cheekbone light
    L.poly(PL([(0.0, -0.5), (0.3, -0.42), (0.34, -0.3), (0.05, -0.32)]), SKL, alpha=0.15)   # forehead light
    L.ellipse(*P(0.3, 0.14), 0.08 * u, 0.05 * u, C['blush'], alpha=0.35 if fem else 0.18)   # cheek warmth
    if cheeks: L.ellipse(*P(0.4, 0.2), 0.12 * u, 0.1 * u, C['blush'], alpha=0.35); L.ellipse(*P(0.44, 0.16), 0.04 * u, 0.025 * u, SKL, alpha=0.7)

    # ---------------- ear ----------------
    ear = PL([(-0.28, -0.04), (-0.18, -0.1), (-0.14, 0.02), (-0.16, 0.16), (-0.24, 0.2), (-0.3, 0.1)])
    L.poly(ear, shade(SK, 0.12), grad=0.2, light=lt); L.stroke(PL([(-0.24, -0.04), (-0.2, 0.04), (-0.22, 0.14)]), SKD, 0.012 * u, alpha=0.7)
    if fem: L.ellipse(*P(-0.22, 0.22), 0.018 * u, 0.018 * u, '#F2D870'); L.ellipse(*P(-0.218, 0.215), 0.006 * u, 0.006 * u, '#FFFFFF')   # earring

    # ---------------- eyes ----------------
    ex = {'surprise': 1.3, 'focus': 0.75, 'smile': 0.75, 'grin': 0.6, 'cheeks': 1.1}.get(expr, 1.0) * (1 - blink)
    lx, ly = look
    for (ecx, ecy, s) in ((0.27, -0.12, 1.0), (0.02, -0.12, 0.72)):   # near eye, far eye (foreshortened)
        rx, ry = 0.085 * u * s, 0.05 * u * (1.15 if fem else 1.0)
        L.poly(ell_pts(*P(ecx, ecy + 0.005), rx * 1.35, ry * 1.4, 0, 16), SKS, alpha=0.14)   # socket
        if ex > 0.05:
            top = [P(ecx - rx / u * 1.0, ecy + 0.005), P(ecx - rx / u * 0.4, ecy - ry / u * 1.0 * ex), P(ecx + rx / u * 0.5, ecy - ry / u * 0.95 * ex), P(ecx + rx / u * 1.0, ecy - 0.002)]
            bot = [P(ecx + rx / u * 1.0, ecy - 0.002), P(ecx + rx / u * 0.3, ecy + ry / u * 0.75 * min(1, ex + 0.3)), P(ecx - rx / u * 0.5, ecy + ry / u * 0.6 * min(1, ex + 0.3))]
            eye = top + bot
            L.poly(eye, '#F4EEE4', grad=0.3, light=(0, -1))
            ir = 0.05 * u * s if fem else 0.044 * u * s
            ix, iy = P(ecx + 0.025 * lx * s, ecy + 0.01 * ly)
            L.ellipse(ix, iy, ir * 0.85, ir, C['iris'], grad=0.4, light=(0, 1)); L.ellipse(ix, iy, ir * 0.45, ir * 0.5, '#140C08')
            L.ellipse(ix + f * ir * 0.3, iy - ir * 0.35, ir * 0.22, ir * 0.22, '#FFFFFF'); L.ellipse(ix - f * ir * 0.3, iy + ir * 0.3, ir * 0.1, ir * 0.1, '#FFFFFF', alpha=0.6)
            L.poly(top + [P(ecx + rx / u * 0.6, ecy - ry / u * 0.4 * ex), P(ecx - rx / u * 0.6, ecy - ry / u * 0.4 * ex)], SKS, alpha=0.3)   # lid shadow on the eyeball
            L.stroke(top, '#1E140E', w * (2.2 if fem else 1.6), w * 1.2)   # upper lid line
            if fem:
                for k in range(4): a = P(ecx + rx / u * (0.2 + k * 0.25), ecy - ry / u * (0.95 - k * 0.15) * ex); L.stroke([a, (a[0] + f * 0.025 * u, a[1] - 0.02 * u)], '#1E140E', w * 0.8, w * 0.3)   # lashes
            L.stroke(bot, SKD, w * 0.7, alpha=0.6)
            L.stroke([P(ecx - rx / u * 0.9, ecy - ry / u * 1.6 * ex - 0.005), P(ecx + rx / u * 0.8, ecy - ry / u * 1.55 * ex - 0.008)], SKS, w * 0.8, alpha=0.5)   # lid crease
        else:
            L.stroke([P(ecx - rx / u, ecy), P(ecx, ecy + 0.018), P(ecx + rx / u, ecy)], '#1E140E', w * 2.0, w * 1.2)   # closed
            if fem:
                for k in range(3): a = P(ecx + rx / u * (0.0 + k * 0.35), ecy + 0.015); L.stroke([a, (a[0] + f * 0.02 * u, a[1] + 0.02 * u)], '#1E140E', w * 0.7, w * 0.3)
        if expr in ('smile', 'grin', 'cheeks'): L.stroke([P(ecx - rx / u * 0.7, ecy + ry / u * 1.4), P(ecx + rx / u * 0.8, ecy + ry / u * 1.3)], SKS, w * 0.9, alpha=0.6)   # cheek push under the eye
        if not fem: [L.stroke([P(ecx + rx / u * 1.1, ecy - 0.01 + k * 0.02), P(ecx + rx / u * 1.6, ecy - 0.02 + k * 0.035)], SKS, w * 0.6, alpha=0.5) for k in range(3) if s == 1.0]   # crow's feet

    # ---------------- brows ----------------
    by = {'surprise': -0.06, 'focus': 0.025, 'smile': -0.01, 'grin': -0.01}.get(expr, 0.0)
    knit = 0.03 if expr == 'focus' else (-0.045 if expr == 'worried' else 0.0)
    bw = (0.016 if fem else 0.028) * u
    L.stroke([P(0.17, -0.22 + by + knit), P(0.27, -0.25 + by), P(0.37, -0.22 + by)], shade(C['hair'], 0.1), bw, bw * 0.4)
    L.stroke([P(-0.06, -0.21 + by), P(0.02, -0.24 + by), P(0.09, -0.22 + by + knit)], shade(C['hair'], 0.1), bw * 0.8, bw * 0.5)

    if C.get('age', 30) >= 50:   # weathered outback face: forehead lines, deeper nasolabial fold, sun spots
        for k in range(3): L.stroke([P(-0.05, -0.33 - k * 0.045), P(0.15, -0.35 - k * 0.045), P(0.35, -0.33 - k * 0.045)], SKS, w * 0.7, alpha=0.4)
        L.stroke(PL([(0.22, 0.16), (0.16, 0.26), (0.13, 0.34)]), SKD, w * 0.9, alpha=0.45); L.stroke(PL([(-0.02, 0.17), (0.0, 0.27)]), SKS, w * 0.7, alpha=0.35)
        for k in range(14): L.ellipse(*P(rng.uniform(-0.05, 0.38), rng.uniform(-0.3, 0.1)), 0.008 * u, 0.006 * u, SKS, alpha=0.3)
    # ---------------- nose ----------------
    nose = PL([(0.13, -0.12), (0.19, 0.04), (0.24, 0.1), (0.2, 0.15), (0.13, 0.14)])
    L.poly(PL([(0.12, -0.1), (0.2, 0.06), (0.24, 0.12), (0.12, 0.15), (0.08, 0.05)]), SKS, alpha=0.25)   # shadow side of the nose
    L.stroke(PL([(0.16, -0.1), (0.21, 0.04), (0.25, 0.1)]), SKL, w * 1.2, alpha=0.6)   # lit bridge
    L.ellipse(*P(0.235, 0.105), 0.03 * u, 0.022 * u, SKL, alpha=0.6); L.ellipse(*P(0.18, 0.14), 0.02 * u, 0.01 * u, SKD, alpha=0.8)   # tip highlight, nostril
    L.stroke(PL([(0.24, 0.12), (0.22, 0.15), (0.17, 0.15)]), SKD, w * 0.9, alpha=0.7)

    # ---------------- mouth ----------------
    mx, my = 0.24, 0.26
    if expr in ('smile', 'grin'):
        o = 0.05 if expr == 'grin' else 0.02
        shape = PL([(mx - 0.13, my - 0.03), (mx - 0.03, my - 0.0), (mx + 0.1, my - 0.035), (mx + 0.06, my + o + 0.02), (mx - 0.06, my + o + 0.03)])
        L.poly(shape, '#5A1E1E'); L.poly(PL([(mx - 0.11, my - 0.025), (mx + 0.08, my - 0.03), (mx + 0.06, my + 0.005), (mx - 0.08, my + 0.01)]), '#F6F0E6')   # teeth
        L.stroke(PL([(mx - 0.14, my - 0.04), (mx - 0.03, my - 0.005), (mx + 0.11, my - 0.045)]), shade(C['lips'], 0.4), w * 1.4, w * 0.8)
        L.stroke(PL([(mx - 0.07, my + o + 0.045), (mx + 0.05, my + o + 0.035)]), C['lips'], w * 1.6, alpha=0.7)
        L.stroke(PL([(mx - 0.15, my - 0.06), (mx - 0.14, my - 0.02)]), SKS, w * 0.8, alpha=0.6); L.stroke(PL([(mx + 0.11, my - 0.07), (mx + 0.12, my - 0.03)]), SKS, w * 0.8, alpha=0.6)   # dimples
    elif expr in ('talk', 'surprise', 'worried') or mouth > 0.05:
        op = max(mouth, {'surprise': 0.7, 'worried': 0.3}.get(expr, 0.0)); ww = 0.07 if expr == 'surprise' else (0.08 if expr == 'worried' else 0.1)
        shape = PL([(mx - ww, my), (mx, my - 0.02), (mx + ww * 0.9, my - 0.005), (mx + ww * 0.6, my + 0.1 * op), (mx - ww * 0.4, my + 0.11 * op)])
        L.poly(shape, '#4A1616'); L.poly(PL([(mx - ww * 0.6, my), (mx + ww * 0.7, my - 0.005), (mx + ww * 0.6, my + 0.015), (mx - ww * 0.5, my + 0.017)]), '#F2ECE2')   # upper teeth
        L.ellipse(*P(mx, my + 0.08 * op), ww * 0.45 * u, 0.025 * u * op + 1, '#C8505A', alpha=0.9)   # tongue
        L.stroke(PL([(mx - ww - 0.01, my - 0.005), (mx, my - 0.03), (mx + ww, my - 0.01)]), C['lips'], w * 1.5, w * 0.8)
        L.stroke(PL([(mx - ww * 0.4, my + 0.11 * op + 0.015), (mx + ww * 0.6, my + 0.1 * op + 0.012)]), C['lips'], w * 1.8, alpha=0.8)
    elif expr == 'cheeks':
        L.stroke(PL([(mx - 0.06, my + 0.01), (mx + 0.0, my - 0.005), (mx + 0.06, my + 0.01)]), shade(C['lips'], 0.3), w * 1.8, w * 1.0)
        L.ellipse(*P(mx, my + 0.035), 0.035 * u, 0.015 * u, C['lips'], alpha=0.7)
    else:
        press = 0.01 if expr == 'focus' else 0.0
        L.stroke(PL([(mx - 0.09, my + 0.005), (mx - 0.01, my - 0.005 + press), (mx + 0.08, my + 0.0)]), shade(C['lips'], 0.4), w * 1.4, w * 0.7)
        L.poly(PL([(mx - 0.08, my - 0.005), (mx - 0.02, my - 0.03), (mx + 0.02, my - 0.022), (mx + 0.08, my - 0.005)]), C['lips'], alpha=0.85)
        L.ellipse(*P(mx - 0.005, my + 0.03), 0.05 * u, 0.016 * u, C['lips'], alpha=0.75); L.ellipse(*P(mx + 0.01, my + 0.028), 0.018 * u, 0.006 * u, light(C['lips'], 0.5), alpha=0.7)
    if not fem: L.stroke(PL([(0.2, 0.12), (0.12, 0.26), (0.13, 0.32)]), SKS, w * 1.0, alpha=0.6)   # nasolabial
    if C.get('stubble'):
        for k in range(160): sx, sy = rng.uniform(-0.02, 0.36), rng.uniform(0.2, jaw_y - 0.03); L.ellipse(*P(sx, sy), 0.0035 * u, 0.0035 * u, C['hair'], alpha=0.45)
    if C.get('beard'):   # short trimmed beard along the jaw, mouth kept clear
        for k in range(220):
            sx = rng.uniform(-0.1, 0.4); sy = rng.uniform(my + 0.05, jaw_y + 0.02) if sx < 0.3 else rng.uniform(0.05, jaw_y)
            L.stroke([P(sx, sy), P(sx + rng.uniform(-0.01, 0.01), sy + 0.025)], rng.choice([C['hair'], C['hair_hi'], shade(C['hair'], 0.3)]), 0.008 * u, 0.003 * u, alpha=0.7)
        L.poly(PL([(mx - 0.12, my - 0.03), (mx - 0.04, my - 0.07), (mx + 0.06, my - 0.07), (mx + 0.13, my - 0.03), (mx + 0.05, my - 0.04), (mx - 0.05, my - 0.035)]), C['hair'], alpha=0.85)   # moustache line
    if C.get('moustache'):
        L.poly(PL([(mx - 0.13, my - 0.04), (mx - 0.06, my - 0.09), (mx + 0.04, my - 0.095), (mx + 0.12, my - 0.06), (mx + 0.14, my - 0.02), (mx + 0.06, my - 0.045), (mx - 0.04, my - 0.04), (mx - 0.12, my - 0.0)]), C['hair'], grad=0.2, light=lt)
        for k in range(10): L.stroke(PL([(mx - 0.1 + k * 0.024, my - 0.085), (mx - 0.11 + k * 0.026, my - 0.035)]), C['hair_hi'], w * 0.5, alpha=0.5)
    if line: outline(L, head, w * 1.6, alpha=0.7)

    # ---------------- hair, front ----------------
    if C['long_hair']:
        crown = PL([(-0.44, -0.2), (-0.42, -0.48), (-0.18, -0.64), (0.14, -0.64), (0.36, -0.5), (0.44, -0.3), (0.3, -0.36), (0.16, -0.32), (0.05, -0.38), (-0.08, -0.3), (-0.2, -0.12), (-0.34, 0.05)])
        L.poly(crown, C['hair'], grad=0.3, light=lt)
        for k in range(22):   # strand flow from the parting
            t = k / 21; x1 = -0.4 + t * 0.82
            L.stroke(PL([(0.0, -0.62), (x1 * 0.7, -0.56 + abs(x1) * 0.1), (x1, -0.38 + abs(x1) * 0.15)]), C['hair_hi'] if k % 4 == 0 else shade(C['hair'], 0.3), w * 0.9, w * 0.3, alpha=0.6)
        L.stroke(PL([(-0.05, -0.6), (0.2, -0.55), (0.34, -0.45)]), light(C['hair_hi'], 0.3), w * 2.2, w * 0.6, alpha=0.6)   # sheen band
        L.poly(PL([(-0.42, -0.1), (-0.5, 0.4), (-0.46, 0.85), (-0.36, 0.6), (-0.3, 0.1)]), C['hair'], grad=0.2, light=lt)   # lock over the far shoulder
        if C.get('bow', C['top_kind'] == 'party'):
            for d in (-1, 1): L.poly(PL([(-0.12, -0.52), (-0.12 + d * 0.09, -0.6), (-0.12 + d * 0.1, -0.46)]), '#E8C04A', grad=0.3, light=lt)   # gold party bow
            L.ellipse(*P(-0.12, -0.53), 0.025 * u, 0.025 * u, shade('#E8C04A', 0.2)); L.ellipse(*P(-0.08, -0.58), 0.01 * u, 0.01 * u, '#FFF6D0')
        if C.get('clip'): L.poly(PL([(-0.3, -0.5), (-0.14, -0.56), (-0.12, -0.5), (-0.28, -0.44)]), C['clip'], grad=0.3, light=lt)   # hair clip
        if C.get('flower'):   # hibiscus tucked behind the ear: five ruffled petals, dark throat, long stamen
            hc = P(-0.36, -0.18)
            for j in range(5): a = j * 1.2566 + 0.3; L.poly(ell_pts(hc[0] + np.cos(a) * 0.07 * u, hc[1] + np.sin(a) * 0.07 * u, 0.075 * u, 0.05 * u, a, 12, 0.12, rng), C['flower'], grad=0.35, light=lt)
            L.ellipse(hc[0], hc[1], 0.035 * u, 0.035 * u, shade(C['flower'], 0.45)); L.stroke([hc, (hc[0] + 0.09 * u, hc[1] - 0.06 * u)], '#F2D060', 0.012 * u); L.ellipse(hc[0] + 0.09 * u, hc[1] - 0.06 * u, 0.015 * u, 0.015 * u, '#E8A030')
    else:
        L.poly(PL([(-0.44, -0.2), (-0.38, -0.44), (0.0, -0.56), (0.3, -0.46), (0.1, -0.36), (-0.12, -0.3), (-0.2, -0.05), (-0.36, 0.08), (-0.44, 0.0)]), C['hair'], grad=0.2, light=lt)
        if C.get('bun'):
            L.poly(ell_pts(*P(-0.36, -0.42), 0.17 * u, 0.15 * u, 0.3, 16), C['hair'], grad=0.3, light=lt); [L.stroke(PL([(-0.46 + k * 0.05, -0.5), (-0.3 + k * 0.03, -0.32)]), C['hair_hi'], w * 0.6, alpha=0.5) for k in range(4)]   # bun
            L.poly(PL([(0.0, -0.56), (0.3, -0.46), (0.36, -0.34), (0.2, -0.4), (0.05, -0.42)]), C['hair'], grad=0.2, light=lt)   # swept front
        elif C.get('sideburns'): L.poly(PL([(-0.16, -0.32), (-0.08, -0.32), (-0.08, 0.1), (-0.13, 0.2), (-0.17, 0.1)]), C['hair'], grad=0.25, light=lt); [L.stroke(PL([(-0.15 + k * 0.015, -0.3), (-0.14 + k * 0.012, 0.12)]), C['hair_hi'], w * 0.4, alpha=0.5) for k in range(5)]   # Biedermeier sideburn
        else: L.stroke(PL([(-0.12, -0.32), (-0.13, 0.04)]), C['hair'], w * 2.2, w * 1.2)   # sideburn
        if C.get('full_hair'):   # full crown with a side parting and a swept forelock (1810s cut)
            cap = PL([(-0.46, -0.18), (-0.47, -0.46), (-0.32, -0.66), (-0.04, -0.76), (0.24, -0.72), (0.42, -0.58), (0.48, -0.42), (0.36, -0.44), (0.3, -0.36), (0.18, -0.42), (0.04, -0.38), (-0.1, -0.32), (-0.2, -0.12), (-0.38, 0.04)])
            L.poly(cap, C['hair'], grad=0.3, light=lt)
            L.poly(PL([(0.02, -0.68), (0.3, -0.62), (0.46, -0.46), (0.4, -0.34), (0.28, -0.44), (0.12, -0.5)]), shade(C['hair'], 0.12), grad=0.3, light=lt)   # forelock mass
            for k in range(18): t = k / 17; L.stroke(PL([(-0.12, -0.72), (-0.12 + (t - 0.3) * 0.5, -0.66), (-0.4 + t * 0.85, -0.42 + abs(t - 0.4) * 0.1)]), C['hair_hi'] if k % 4 == 0 else shade(C['hair'], 0.3), w * 0.8, w * 0.3, alpha=0.55)   # strands from the parting
            L.stroke(PL([(-0.14, -0.74), (-0.1, -0.6)]), shade(C['hair'], 0.5), w * 0.7, alpha=0.7)   # parting line
            L.stroke(PL([(0.0, -0.7), (0.22, -0.66), (0.36, -0.56)]), light(C['hair_hi'], 0.3), w * 2.0, w * 0.6, alpha=0.55)   # sheen band
        for k in range(12): L.stroke(PL([(-0.38 + k * 0.03, -0.3), (-0.42 + k * 0.03, -0.1)]), C['hair_hi'], w * 0.5, alpha=0.45)
    if C.get('hat_kind') == 'ushanka':
        F, F2 = '#5A4636', '#7A6450'
        crown = PL([(-0.46, -0.3), (-0.44, -0.62), (-0.1, -0.78), (0.3, -0.72), (0.5, -0.5), (0.5, -0.32)])
        L.poly(crown, F, grad=0.3, light=lt)
        for k in range(60): a = P(rng.uniform(-0.44, 0.48), rng.uniform(-0.75, -0.35)); L.stroke([a, (a[0] + f * rng.uniform(-0.02, 0.02) * u, a[1] - 0.03 * u)], rng.choice([F2, shade(F, 0.3), '#8A7460']), 0.008 * u, 0.002 * u, alpha=0.7)   # fur
        L.poly(PL([(-0.5, -0.36), (-0.1, -0.44), (0.3, -0.42), (0.56, -0.34), (0.56, -0.24), (0.3, -0.3), (-0.1, -0.32), (-0.5, -0.22)]), F2, grad=0.3, light=lt)   # turned-up front flap
        for k in range(30): a = P(rng.uniform(-0.48, 0.54), rng.uniform(-0.42, -0.26)); L.stroke([a, (a[0], a[1] - 0.025 * u)], '#9A8470', 0.007 * u, 0.002 * u, alpha=0.6)
        L.poly(PL([(-0.52, -0.36), (-0.34, -0.36), (-0.33, -0.16), (-0.44, -0.1), (-0.53, -0.18)]), F2, grad=0.25, light=lt); L.stroke(PL([(-0.44, -0.12), (-0.4, -0.3)]), '#3A2A20', w * 0.8)   # ear flap tied up, with its tie
        L.ellipse(*P(0.18, -0.36), 0.04 * u, 0.04 * u, '#C9302C'); L.ellipse(*P(0.19, -0.37), 0.012 * u, 0.012 * u, '#F2A090')   # red star badge
        L.stroke(PL([(-0.5, -0.36), (0.56, -0.34)]), LINE_INK, w * 1.4, alpha=0.5)
    if C.get('hat_kind') == 'hood':
        HD = C['top']
        L.poly(PL([(-0.46, -0.24), (-0.4, -0.52), (-0.1, -0.66), (0.24, -0.62), (0.46, -0.44), (0.5, -0.26), (0.3, -0.4), (0.0, -0.46), (-0.3, -0.38)]), HD, grad=0.35, light=lt)   # hood front over the hair
        A = np.linspace(np.pi * 0.66, np.pi * 2.34, 60); R = lambda a, r: P(0.03 + np.cos(a) * r * 0.88, -0.08 + np.sin(a) * r * 0.97)
        outer = [R(a, 0.74 + 0.03 * np.sin(a * 9) + 0.02 * np.sin(a * 23)) for a in A]; inner = [R(a, 0.6) for a in A[::-1]]
        L.poly(outer + inner, '#B8A484', grad=0.3, light=lt)   # ruff base mass
        for k in range(80):   # soft clumps, lit toward the sun
            a = rng.uniform(np.pi * 0.68, np.pi * 2.32); r = rng.uniform(0.62, 0.72); x, y = R(a, r); lit = np.cos(a) * 0.6 - np.sin(a) * 0.8
            L.poly(ell_pts(x, y, rng.uniform(0.04, 0.07) * u, rng.uniform(0.03, 0.05) * u, a, 10), '#F2E8D4' if lit > 0.3 else ('#D8C8AA' if lit > -0.3 else '#9A8668'), alpha=0.75)
        for k in range(220):   # fine tufts along the outer edge, curling with the ring
            a = rng.uniform(np.pi * 0.68, np.pi * 2.32); r = rng.uniform(0.68, 0.76); x0, y0 = R(a, r); x1, y1 = R(a + rng.uniform(-0.08, 0.08), r + rng.uniform(0.03, 0.06))
            L.stroke([(x0, y0), (x1, y1)], rng.choice(['#F4ECDA', '#E2D4B8', '#C2AE8C', '#8A7658']), 0.012 * u, 0.003 * u, alpha=0.6)
        L.stroke(inner, '#6A5A44', 0.012 * u, alpha=0.45)   # shadow where the ruff meets the face
    if C.get('braid'):   # long hair tied back, braid over the shoulder
        L.poly(PL([(-0.46, -0.1), (-0.42, -0.5), (-0.1, -0.62), (0.28, -0.54), (0.4, -0.36), (0.1, -0.42), (-0.15, -0.36), (-0.28, -0.1)]), C['hair'], grad=0.3, light=lt)   # full hair swept back
        for k in range(14): L.stroke(PL([(0.3 - k * 0.05, -0.5 + k * 0.01), (-0.3 - k * 0.012, -0.3 + k * 0.02)]), C['hair_hi'], 0.008 * u, alpha=0.5)
        bp = [(-0.44, -0.05 + k * 0.09) for k in range(8)]
        L.stroke(PL(bp), shade(C['hair'], 0.2), 0.09 * u, 0.05 * u)   # braid body
        for k in range(len(bp) - 1): x0, y0 = bp[k]; L.stroke(PL([(x0 - 0.04, y0), (x0 + 0.03, y0 + 0.07)]), C['hair_hi'], 0.025 * u, alpha=0.7); L.stroke(PL([(x0 + 0.04, y0 + 0.03), (x0 - 0.03, y0 + 0.09)]), shade(C['hair'], 0.4), 0.02 * u, alpha=0.6)   # plaits
        L.stroke(PL([(-0.46, 0.62), (-0.42, 0.64)]), '#8A3A2A', 0.04 * u)   # leather tie
    if C.get('hat_kind') == 'beanie':
        Hc = C.get('hat_col', '#C9502C'); cap = PL([(-0.46, -0.24), (-0.44, -0.58), (-0.15, -0.8), (0.2, -0.78), (0.44, -0.56), (0.48, -0.26)])
        L.poly(cap, Hc, grad=0.35, light=lt)
        for k in range(14): L.stroke(PL([(-0.42 + k * 0.065, -0.3), (-0.4 + k * 0.06, -0.72 + abs(k - 7) * 0.012)]), shade(Hc, 0.3), 0.012 * u, alpha=0.5)   # rib knit
        L.poly(PL([(-0.5, -0.36), (0.5, -0.36), (0.52, -0.22), (-0.5, -0.2)]), shade(Hc, 0.1), grad=0.3, light=lt); [L.stroke(PL([(-0.48 + k * 0.05, -0.35), (-0.48 + k * 0.05, -0.22)]), shade(Hc, 0.35), 0.01 * u, alpha=0.6) for k in range(20)]   # turned-up cuff
        pc = P(0.02, -0.86); L.poly(ell_pts(pc[0], pc[1], 0.13 * u, 0.12 * u, 0, 16), light(Hc, 0.15), grad=0.35, light=lt)   # pompom
        for k in range(40): a = rng.uniform(0, 6.28); r = 0.12 * u; L.stroke([(pc[0] + np.cos(a) * r * 0.6, pc[1] + np.sin(a) * r * 0.6), (pc[0] + np.cos(a) * r * 1.1, pc[1] + np.sin(a) * r * 1.1)], rng.choice([light(Hc, 0.35), shade(Hc, 0.2)]), 0.012 * u, 0.004 * u, alpha=0.7)
        if line: outline(L, cap, w * 1.2, closed=False, alpha=0.6)
    if C.get('hat_kind') == 'flatcap':   # 1900s flat cap: soft crown pulled forward, short peak, tweed
        Hc = C.get('hat_col', '#4A443E')
        cap = PL([(-0.48, -0.28), (-0.46, -0.56), (-0.2, -0.74), (0.18, -0.74), (0.46, -0.6), (0.62, -0.42), (0.5, -0.34), (0.1, -0.34)])
        L.poly(cap, Hc, grad=0.35, light=lt)
        L.poly(PL([(0.18, -0.4), (0.66, -0.42), (0.72, -0.34), (0.52, -0.3), (0.16, -0.32)]), shade(Hc, 0.2), grad=0.3, light=lt)   # peak
        L.poly(PL([(-0.36, -0.3), (0.5, -0.32), (0.52, -0.22), (-0.3, -0.18)]), '#2A1E3A', alpha=0.18)   # peak shadow on the brow
        for k in range(120): L.ellipse(*P(rng.uniform(-0.44, 0.5), rng.uniform(-0.7, -0.36)), 0.004 * u, 0.004 * u, light(Hc, 0.25) if k % 2 else shade(Hc, 0.25), alpha=0.5)   # tweed
        L.stroke(PL([(-0.2, -0.72), (0.0, -0.5), (0.3, -0.42)]), shade(Hc, 0.3), 0.008 * u, alpha=0.6)   # crown seam
        if line: outline(L, cap, w * 1.2, alpha=0.6)
    if C.get('hat_kind') == 'bushhat':   # wide soft-brim outback hat: floppy brim, sweat-stained band, fraying edge
        H = C.get('hat_col', '#B8A07A')
        L.poly(PL([(-0.38, -0.32), (0.38, -0.32), (0.44, -0.1), (0.2, -0.14), (-0.32, -0.04)]), '#2A1E3A', alpha=0.2)   # brim shadow
        brim = [P(np.cos(a) * 0.95, -0.36 + np.sin(a) * 0.17 + 0.04 * np.cos(a * 2)) for a in np.linspace(0, 2 * np.pi, 34)]
        L.poly(brim, H, grad=0.35, light=lt); L.stroke(brim + [brim[0]], shade(H, 0.45), w * 1.3, alpha=0.6)
        L.poly([P(np.cos(a) * 0.95, -0.36 + np.sin(a) * 0.17 + 0.04 * np.cos(a * 2)) for a in np.linspace(0.1, np.pi - 0.1, 16)] + [P(-0.5, -0.32), P(0.5, -0.32)], shade(H, 0.25), alpha=0.5)   # underside of the near brim
        crown = PL([(-0.4, -0.39), (-0.36, -0.7), (-0.15, -0.84), (0.15, -0.84), (0.38, -0.7), (0.42, -0.4)])
        L.poly(crown, light(H, 0.05), grad=0.35, light=lt); L.stroke(PL([(-0.1, -0.84), (0.0, -0.7), (0.12, -0.84)]), shade(H, 0.35), w * 1.2, alpha=0.7)   # crown dent
        L.stroke(PL([(-0.4, -0.45), (0.42, -0.46)]), C.get('band', '#5A3A24'), w * 3.5); L.poly(ell_pts(*P(-0.1, -0.5), 0.2 * u, 0.05 * u, 0, 12), shade(H, 0.3), alpha=0.35)   # band + sweat stain
        for k in range(26): a = rng.uniform(0, 2 * np.pi); L.stroke([P(np.cos(a) * 0.93, -0.36 + np.sin(a) * 0.17), P(np.cos(a) * 0.97, -0.35 + np.sin(a) * 0.18)], shade(H, 0.4), w * 0.5, alpha=0.6)   # fraying
        for k in range(60): L.ellipse(*P(rng.uniform(-0.8, 0.8), rng.uniform(-0.8, -0.3)), 0.004 * u, 0.004 * u, '#C89A6A', alpha=0.35)   # dust
        if line: outline(L, crown, w * 1.2, closed=False, alpha=0.6)
    if C.get('hat_kind') == 'sailor':   # white 'dixie cup' sailor cap: upturned stitched brim, rounded crown, navy cap tally
        H = C.get('hat_col', '#F4F2EC')
        crown = [P(np.cos(a) * 0.4, -0.42 + np.sin(a) * 0.42) for a in np.linspace(np.pi, 2 * np.pi, 20)]
        L.poly(crown, H, grad=0.45, light=lt); L.poly(ell_pts(*P(-0.12, -0.7), 0.1 * u, 0.06 * u, -0.4, 10), '#FFFFFF', alpha=0.6)
        brim = PL([(-0.5, -0.5), (-0.44, -0.3), (0.46, -0.3), (0.52, -0.5), (0.4, -0.44), (-0.38, -0.44)])
        L.poly(brim, shade(H, 0.08), grad=0.35, light=lt)
        for k in range(3): L.stroke(PL([(-0.44, -0.34 - k * 0.04), (0.46, -0.34 - k * 0.04)]), shade(H, 0.25), w * 0.6, alpha=0.5)   # brim stitching
        L.stroke(PL([(-0.4, -0.47), (0.42, -0.47)]), C.get('band', '#1E2A4A'), w * 2.6)
        if line: outline(L, crown, w * 1.2, closed=False, alpha=0.6); outline(L, brim, w * 1.0, alpha=0.5)
    if C.get('hat_kind') == 'hardhat':   # 1933 'hard-boiled' hat: steamed canvas and black resin shell, raised centre ridge, short all-round brim, leather band
        H = C.get('hat_col', '#5A4A3A'); HL, HD = light(H, 0.3), shade(H, 0.35)
        L.poly(PL([(-0.4, -0.3), (0.42, -0.3), (0.46, -0.14), (0.2, -0.18), (-0.3, -0.08)]), '#2A1E3A', alpha=0.22)   # brim shadow on the brow
        brim = ell_pts(*P(0.04, -0.34), 0.66 * u, 0.1 * u, -0.05 * f, 28)
        L.poly(brim, HD, grad=0.4, light=lt)
        crown = PL([(-0.46, -0.34), (-0.48, -0.56), (-0.32, -0.74), (0.0, -0.82), (0.34, -0.76), (0.52, -0.58), (0.52, -0.34)])
        L.poly(crown, H, grad=0.45, light=lt)
        L.stroke(PL([(-0.36, -0.7), (0.0, -0.8), (0.36, -0.72)]), HL, w * 3.0, w * 1.2, alpha=0.7)   # centre ridge catching the light
        for k in range(5): L.stroke(PL([(-0.4 + k * 0.2, -0.36), (-0.36 + k * 0.18, -0.72 + abs(k - 2) * 0.04)]), HD, w * 0.8, alpha=0.45)   # moulded ribs
        L.poly(PL([(-0.47, -0.34), (0.52, -0.34), (0.52, -0.42), (-0.47, -0.42)]), '#3A2A1E', grad=0.3, light=lt)   # leather band
        for k in range(8): L.ellipse(*P(-0.4 + k * 0.12, -0.38), 0.008 * u, 0.008 * u, '#B8A070')   # rivets
        L.poly(ell_pts(*P(0.22, -0.64), 0.12 * u, 0.05 * u, -0.4, 12), '#FFFFFF', alpha=0.25)
        for k in range(10): L.ellipse(*P(rng.uniform(-0.4, 0.45), rng.uniform(-0.7, -0.4)), 0.01 * u, 0.008 * u, '#C8582A', alpha=0.5)   # red-lead primer flecks
        if line: outline(L, crown, w * 1.2, closed=False, alpha=0.6)
    if C.get('hat_kind') == 'peaked':   # 1920s keeper's peaked cap: wide flat top, band, gold badge, black patent peak
        H = C.get('hat_col', '#2A3450')
        L.poly(PL([(-0.38, -0.32), (0.38, -0.32), (0.42, -0.14), (0.18, -0.16), (-0.3, -0.06)]), '#2A1E3A', alpha=0.2)
        crown = PL([(-0.42, -0.32), (-0.5, -0.66), (-0.2, -0.78), (0.3, -0.78), (0.58, -0.64), (0.44, -0.32)])
        L.poly(crown, H, grad=0.4, light=lt); L.stroke(PL([(-0.48, -0.66), (0.56, -0.64)]), light(H, 0.25), w * 1.2, alpha=0.6)
        L.poly(PL([(-0.46, -0.28), (0.48, -0.28), (0.48, -0.44), (-0.46, -0.44)]), shade(H, 0.3), grad=0.3, light=lt)
        L.poly(PL([(0.0, -0.3), (0.62, -0.26), (0.68, -0.16), (0.0, -0.2)]), '#121214', grad=0.5, light=lt); L.stroke(PL([(0.05, -0.27), (0.6, -0.24)]), '#5A5A64', w * 0.8, alpha=0.6)
        L.poly(ell_pts(*P(0.04, -0.54), 0.08 * u, 0.07 * u, 0, 12), C.get('band', '#C8A040'), grad=0.4, light=lt); L.ellipse(*P(0.02, -0.56), 0.025 * u, 0.02 * u, '#FFF2C0', alpha=0.8)   # badge
        L.stroke(PL([(-0.46, -0.3), (0.48, -0.3)]), C.get('band', '#C8A040'), w * 0.8, alpha=0.7)   # chin-strap cord
        if line: outline(L, PL([(-0.46, -0.44), (-0.5, -0.66), (-0.2, -0.78), (0.3, -0.78), (0.58, -0.64), (0.48, -0.44)]), w * 1.2, closed=False, alpha=0.6)
    if C.get('hat_kind') in ('fedora', 'bowler', 'kepi'):   # 1920s: snap-brim fedora with pinch and ribbon; hard round bowler; French police kepi
        H = C.get('hat_col', '#3A3A40'); kind = C['hat_kind']
        L.poly(PL([(-0.38, -0.32), (0.38, -0.32), (0.42, -0.12), (0.18, -0.16), (-0.3, -0.06)]), '#2A1E3A', alpha=0.2)   # brim shadow on the brow
        if kind == 'kepi':
            crown = PL([(-0.42, -0.3), (-0.38, -0.86), (0.36, -0.9), (0.44, -0.3)])
            L.poly(crown, H, grad=0.35, light=lt); L.poly(PL([(-0.44, -0.26), (0.46, -0.26), (0.46, -0.4), (-0.44, -0.4)]), C.get('band', '#C9302C'), grad=0.3, light=lt)
            L.poly(PL([(0.1, -0.3), (0.66, -0.26), (0.7, -0.18), (0.1, -0.2)]), '#1A1A1E', grad=0.4, light=lt)   # leather peak
            L.ellipse(*P(0.0, -0.62), 0.06 * u, 0.07 * u, '#E8C04A'); L.stroke(PL([(-0.4, -0.84), (0.36, -0.88)]), '#E8C04A', w * 1.2, alpha=0.7)   # badge, piping
            if line: outline(L, crown, w * 1.2, alpha=0.6)
        else:
            rb = 0.78 if kind == 'fedora' else 0.66
            brim = [P(np.cos(a) * rb, -0.36 + np.sin(a) * 0.13 - (0.05 * abs(np.cos(a)) if kind == 'bowler' else (0.03 * np.sin(a))) ) for a in np.linspace(0, 2 * np.pi, 34)]
            L.poly(brim, shade(H, 0.08), grad=0.35, light=lt); L.stroke(brim + [brim[0]], shade(H, 0.5), w * 1.2, alpha=0.6)
            if kind == 'fedora':
                crown = PL([(-0.4, -0.39), (-0.36, -0.72), (-0.16, -0.82), (0.0, -0.74), (0.16, -0.82), (0.36, -0.72), (0.42, -0.4)])
                L.poly(crown, H, grad=0.4, light=lt); L.stroke(PL([(0.0, -0.76), (0.02, -0.56)]), shade(H, 0.4), w * 1.4, alpha=0.7)   # centre crease
                for x0 in (-0.22, 0.24): L.poly(ell_pts(*P(x0, -0.64), 0.05 * u, 0.09 * u, 0, 10), shade(H, 0.25), alpha=0.5)   # front pinches
            else:
                crown = [P(np.cos(a) * 0.42, -0.4 + np.sin(a) * 0.5) for a in np.linspace(np.pi, 2 * np.pi, 20)]
                L.poly(crown, H, grad=0.45, light=lt); L.poly(ell_pts(*P(-0.14, -0.72), 0.1 * u, 0.06 * u, -0.4, 12), light(H, 0.35), alpha=0.6)   # hard sheen
            L.stroke(PL([(-0.41, -0.46), (0.42, -0.47)]), C.get('band', '#1A1A1E'), w * 3.2); L.poly(ell_pts(*P(-0.36, -0.47), 0.05 * u, 0.04 * u, 0, 8), C.get('band', '#1A1A1E'))   # ribbon and bow
            if line: outline(L, crown, w * 1.2, closed=False, alpha=0.6)
    if C.get('hat_kind') == 'helmet1896':   # Victorian police helmet: tall felt dome, rose top, star badge
        H = C.get('hat_col', '#1A1E2E')
        L.poly(PL([(-0.38, -0.32), (0.38, -0.32), (0.42, -0.14), (0.18, -0.16), (-0.3, -0.06)]), '#2A1E3A', alpha=0.2)
        crown = PL([(-0.46, -0.3), (-0.44, -0.78), (-0.24, -1.08), (0.0, -1.16), (0.24, -1.08), (0.46, -0.78), (0.5, -0.3)])
        L.poly(crown, H, grad=0.4, light=lt); L.poly(ell_pts(*P(-0.16, -0.86), 0.08 * u, 0.16 * u, -0.3, 12), light(H, 0.3), alpha=0.5)
        L.poly(PL([(-0.5, -0.26), (0.56, -0.24), (0.6, -0.34), (-0.5, -0.36)]), shade(H, 0.3), grad=0.3, light=lt)
        star = [P(0.04 + np.cos(a) * (0.12 if j % 2 == 0 else 0.06), -0.6 + np.sin(a) * (0.12 if j % 2 == 0 else 0.06)) for j, a in enumerate(np.linspace(-np.pi / 2, 1.5 * np.pi, 17)[:16])]
        L.poly(star, '#D8D8E0', grad=0.4, light=lt, smooth=False); L.ellipse(*P(0.0, -1.18), 0.05 * u, 0.05 * u, '#D8D8E0')
        if line: outline(L, crown, w * 1.2, closed=False, alpha=0.6)
    if C.get('hat_kind') == 'campaign':
        H = C.get('hat_col', '#8A6E48')
        brim = ell_pts(*P(0.02, -0.36), 0.78 * u, 0.12 * u, -0.05 * f, 30)
        L.poly(PL([(-0.36, -0.32), (0.36, -0.32), (0.42, -0.14), (0.2, -0.18), (-0.3, -0.08)]), '#2A1E3A', alpha=0.16)
        L.poly(brim, H, grad=0.35, light=lt); L.stroke(brim + [brim[0]], shade(H, 0.4), w * 1.2, alpha=0.6)
        crown = PL([(-0.36, -0.39), (-0.3, -0.62), (-0.12, -0.84), (0.0, -0.9), (0.12, -0.84), (0.34, -0.62), (0.4, -0.4)])
        L.poly(crown, light(H, 0.06), grad=0.35, light=lt)
        for x0 in (-0.12, 0.0, 0.12): L.stroke(PL([(x0, -0.86), (x0 * 1.6, -0.55)]), shade(H, 0.35), w * 1.2, alpha=0.7)   # Montana pinch dents
        L.stroke(PL([(-0.36, -0.44), (0.4, -0.45)]), '#3A2A1E', w * 3.5); L.ellipse(*P(0.3, -0.45), 0.03 * u, 0.025 * u, '#C8A040')   # leather band and acorns
        if line: outline(L, crown, w * 1.2, closed=False, alpha=0.6)
    if C.get('freckles'):
        for k in range(40): fx, fy = rng.uniform(0.0, 0.42), rng.uniform(-0.02, 0.1); L.ellipse(*P(fx, fy), 0.006 * u, 0.006 * u, '#B8704A', alpha=rng.uniform(0.3, 0.6))
    if C.get('glasses'):   # thin tortoiseshell frames
        for (gx, s_) in ((0.27, 1.0), (0.02, 0.72)): L.stroke([P(gx + np.cos(a) * 0.1 * s_, -0.12 + np.sin(a) * 0.075) for a in np.linspace(0, 6.3, 24)], '#5A3A22', w * 1.3)
        L.stroke([P(0.11, -0.13), P(0.17, -0.14)], '#5A3A22', w * 1.2); L.stroke([P(0.37, -0.13), P(0.46, -0.1)], '#5A3A22', w * 1.2)
        L.stroke([P(0.22, -0.18), P(0.3, -0.16)], '#FFFFFF', w * 0.8, alpha=0.5)
    if C.get('sweat'):
        for (sx, sy) in ((0.36, -0.28), (0.42, -0.02), (-0.02, -0.3)): L.poly(PL([(sx, sy - 0.04), (sx + 0.018, sy), (sx, sy + 0.015), (sx - 0.018, sy)]), '#E8F4FF', alpha=0.85); L.ellipse(*P(sx + 0.004, sy - 0.004), 0.005 * u, 0.005 * u, '#FFFFFF')
    if C.get('glow'): L.poly(PL([(0.05, -0.5), (0.4, -0.42), (0.44, 0.1), (0.3, 0.36), (0.1, 0.4), (0.02, 0.1)]), C['glow'], alpha=0.2)   # coloured key light on the face
    if C.get('hat'):
        H = C['hat']
        brim = ell_pts(*P(0.0, -0.34), 0.85 * u, 0.15 * u, -0.06 * f, 30)
        L.poly(PL([(-0.36, -0.32), (0.36, -0.32), (0.42, -0.16), (0.2, -0.2), (-0.3, -0.1)]), '#2A1E3A', alpha=0.16)   # brim shadow on the face
        L.poly(brim, H, grad=0.35, light=lt)
        for k in range(16): a = k * 0.39; L.stroke([P(np.cos(a) * 0.36, -0.34 + np.sin(a) * 0.06), P(np.cos(a) * 0.82, -0.34 + np.sin(a) * 0.14)], shade(H, 0.2), w * 0.6, alpha=0.5)
        crown = PL([(-0.38, -0.37), (-0.34, -0.76), (0.02, -0.85), (0.38, -0.76), (0.42, -0.39)])
        L.poly(crown, light(H, 0.08), grad=0.35, light=lt)
        for k in range(11): L.stroke(PL([(-0.33 + k * 0.07, -0.76), (-0.35 + k * 0.075, -0.4)]), shade(H, 0.18), w * 0.6, alpha=0.5)
        for k in range(5): L.stroke(PL([(-0.36, -0.48 - k * 0.06), (0.4, -0.48 - k * 0.06)]), shade(H, 0.12), w * 0.5, alpha=0.4)
        L.stroke(PL([(-0.37, -0.44), (0.41, -0.45)]), '#2A1E1A', w * 4.5)
        L.stroke([p for p in brim if p[1] > cy - 0.34 * u], light(H, 0.3), w * 1.4, alpha=0.6)
        if line: outline(L, brim, w * 1.2, alpha=0.6); outline(L, crown, w * 1.2, closed=False, alpha=0.6)
    # rim light down the sun side of the face
    L.stroke(PL([(0.36, -0.42), (0.43, -0.2), (0.45, -0.04)]), light(SK, 0.55), w * 1.4, w * 0.4, alpha=0.6)
    if C.get('hat_kind') == 'foxhat':   # Sakha tall round fox-fur hat: russet guard hair, cream underfur rim, beaded band, ear flaps down
        F = C.get('hat_col', '#C8743A'); FD = shade(F, 0.35); FL = light(F, 0.35)
        crown = PL([(-0.5, -0.26), (-0.56, -0.55), (-0.42, -0.86), (-0.08, -1.0), (0.3, -0.95), (0.56, -0.72), (0.58, -0.4), (0.54, -0.24)])
        L.poly(crown, F, grad=0.4, light=lt)
        for k in range(320):   # guard hair, lit side warm, shadow side dark, tips curling up and out
            a = P(rng.uniform(-0.5, 0.54), rng.uniform(-0.86, -0.34)); lit_ = (a[0] - cx) * f / u * 0.8 - (a[1] - cy) / u * 0.4
            L.stroke([a, (a[0] + f * rng.uniform(0.01, 0.04) * u, a[1] + rng.uniform(0.02, 0.05) * u)], FL if lit_ > 0.45 else (F if lit_ > 0.1 else FD), 0.009 * u, 0.002 * u, alpha=0.65)
        L.poly(PL([(-0.52, -0.3), (-0.5, -0.5), (0.1, -0.56), (0.56, -0.48), (0.56, -0.3)]), FD, alpha=0.35)   # underside of the fur ball, in shadow
        for k in range(14): t = k / 13; L.poly(ell_pts(*P(-0.46 + t * 0.98, -0.9 + abs(t - 0.45) ** 1.6 * 0.6), 0.07 * u, 0.05 * u, 0, 10), FL if t > 0.4 else F, alpha=0.55)   # soft tufts breaking the crown silhouette
        L.ellipse(*P(0.25, -0.78), 0.18 * u, 0.1 * u, light(F, 0.55), alpha=0.25)   # sheen where the sun hits the fur
        for side in (-1, 1):   # ear flaps hanging down beside the face
            x0 = 0.5 if side > 0 else -0.5
            flap = PL([(x0 - 0.1 * side, -0.3), (x0 + 0.06 * side, -0.28), (x0 + 0.08 * side, 0.12), (x0 - 0.02 * side, 0.24), (x0 - 0.12 * side, 0.1)])
            L.poly(flap, F if side < 0 else FL, grad=0.3, light=lt)
            for k in range(26): a = P(x0 + rng.uniform(-0.1, 0.06) * side, rng.uniform(-0.28, 0.2)); L.stroke([a, (a[0], a[1] + 0.03 * u)], rng.choice([FD, FL, '#E8D8C0']), 0.008 * u, 0.002 * u, alpha=0.55)
        band = PL([(-0.54, -0.36), (-0.2, -0.43), (0.2, -0.43), (0.58, -0.36), (0.58, -0.26), (0.2, -0.32), (-0.2, -0.32), (-0.54, -0.26)])
        L.poly(band, '#E8DCC4', grad=0.3, light=lt)   # cream underfur rim
        for k in range(40): a = P(rng.uniform(-0.52, 0.56), rng.uniform(-0.42, -0.27)); L.stroke([a, (a[0] + f * 0.01 * u, a[1] + 0.025 * u)], rng.choice(['#F4ECDE', '#D0C0A4', '#FFFFFF']), 0.008 * u, 0.002 * u, alpha=0.6)
        for k in range(11):   # beaded band: red, white, blue diamonds on black cloth
            t = k / 10; x = -0.4 + t * 0.84; y = -0.47 - 0.03 * (1 - abs(t - 0.5) * 2)
            L.poly(PL([(x, y - 0.035), (x + 0.035, y), (x, y + 0.035), (x - 0.035, y)]), ['#C9302C', '#F4F2EC', '#2E5AA8'][k % 3]); L.ellipse(*P(x, y), 0.008 * u, 0.008 * u, '#E8C84A')
        L.stroke(PL([(-0.44, -0.51), (0.46, -0.51)]), '#1E1A1E', w * 1.6, alpha=0.7); L.stroke(PL([(-0.44, -0.43), (0.46, -0.43)]), '#1E1A1E', w * 1.6, alpha=0.7)
        L.poly(PL([(-0.36, -0.28), (0.5, -0.26), (0.5, -0.18), (-0.3, -0.16)]), '#2A1E3A', alpha=0.16)   # rim shadow on the brow
        if line: outline(L, crown, w * 1.1, closed=False, alpha=0.5)
    if C.get('beads'):   # Sakha beaded trim down the coat front and along the collar
        for k in range(9): a = P(0.24, 0.78 + k * 0.08); L.poly(ell_pts(a[0], a[1], 0.025 * u, 0.02 * u, 0, 8), ['#C9302C', '#F4F2EC', '#2E8AA8'][k % 3])
        for k in range(12): t = k / 11; a = P(-0.4 + t * 0.88, 0.62 + abs(t - 0.45) * 0.08); L.ellipse(a[0], a[1], 0.014 * u, 0.014 * u, ['#E8C84A', '#C9302C'][k % 2])
    fz = C.get('frost', 0.0)
    if fz > 0:   # hoarfrost: white rime on brows, lashes, hat rim and the fur at the cheeks
        for (bx, by_, n) in ((0.27, -0.24, 16), (0.02, -0.23, 10)):
            for k in range(n): a = P(bx + rng.uniform(-0.1, 0.1), by_ + rng.uniform(-0.02, 0.02)); L.stroke([a, (a[0] + rng.uniform(-0.01, 0.01) * u, a[1] - rng.uniform(0.01, 0.025) * u)], '#FFFFFF', 0.008 * u, 0.003 * u, alpha=fz)
        for (ecx, s_) in ((0.27, 1.0), (0.02, 0.72)):
            for k in range(7): a = P(ecx - 0.07 * s_ + k * 0.024 * s_, -0.16); L.ellipse(a[0], a[1], 0.009 * u, 0.007 * u, '#FFFFFF', alpha=fz)   # frozen lashes
        for k in range(int(60 * fz)): a = P(rng.uniform(-0.5, 0.56), rng.uniform(-0.36, -0.24)); L.ellipse(a[0], a[1], rng.uniform(0.006, 0.014) * u, rng.uniform(0.005, 0.01) * u, '#FFFFFF', alpha=0.9)
        for k in range(int(30 * fz)): a = P(rng.choice([-0.48, 0.52]) + rng.uniform(-0.05, 0.05), rng.uniform(-0.2, 0.2)); L.ellipse(a[0], a[1], 0.008 * u, 0.006 * u, '#FFFFFF', alpha=0.85)
        L.poly(PL([(0.22, 0.02), (0.36, 0.0), (0.4, 0.1), (0.26, 0.12)]), '#F4A0A0', alpha=0.25 * fz)   # cold-flushed cheek
    if C.get('breath'):   # breath plume, curling forward into the cold
        bx, by2 = P(0.42, 0.28)
        for k in range(12): t = k / 11; L.ellipse(bx + f * t * 0.6 * u, by2 - t * 0.16 * u + np.sin(t * 5) * 0.02 * u, (0.05 + t * 0.16) * u, (0.035 + t * 0.09) * u, '#FFFFFF', alpha=0.4 * (1 - t * 0.7))
        L.ellipse(bx + f * 0.12 * u, by2 - 0.02 * u, 0.06 * u, 0.04 * u, '#FFFFFF', alpha=0.6)
    return dict(mouth=P(mx, my), eye=P(0.27, -0.12))
