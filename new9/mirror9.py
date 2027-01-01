import hero
from hero import *
C_ = dict(IV='#1c1926', IV2='#0d0b14', NV='#3a4062', NV2='#181a2e', GO='#a9b4cf', GOl='#eef2ff', CR='#4a4468', CR2='#25213a', TL='#cfe4ff', ST='#50566e', ST2='#9aa6c8', LE='#17141f', LE2='#0c0a12')
for k, v in C_.items(): setattr(hero, k, v)
c, P9 = hero.make('mirror', dict(skin='#cfcbe2', hair='#d8dfee', browc='#aeb6cc', eye=[('#2a2c44', '#7d88b4', '#cfe0ff', '#ffffff')], lashc='#1a1826', pupil='slit'))
sheet9(c, P9, '/tmp/c9_mirror.png', ((0, None, None), (-.65, None, None), (3.14, None, None)), W=430, H=900, hc=('#7a84a4', '#d8dfee', '#ffffff', '#8fb8ff'))
