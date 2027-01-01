from view9 import *
from hero_hair import *
s = Base('C').use(); b = vb.Body(leg=1.05, torso=1.0, arm=1.02, sh=1.10, hip=.98, waist=.97, depth=1.03, thick=(1.10, 1.06, 1.06, 1.04), neck=1.04, head=.97, hand=1.03)
o = dict(skin='#ffe6d6', hair='#1c1c2a', eye=[('#06222e', '#0f7f8c', '#46dccb', '#e6fff6')], pupil='star', lw=1.6, bw=2.6, ir=1.10, lashc='#120e18', eh=.90, ew=1.03, tilt=.07, by=-.0055, btilt=.10, jaw=.006, jw=.05)
c = Char9('shihab', b, o); put_face(c, s, o); P = finish(c, s, shihab_hair(s)); head9(c, P, '/home/claude/new9/p.png', sp=.62, dy=-.05)
