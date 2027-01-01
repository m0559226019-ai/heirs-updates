from kit9 import *
s = Base('C').use(); b = vb.Body(leg=1.05, torso=1.0, arm=1.02, sh=1.10, hip=.98, waist=.97, depth=1.03, thick=(1.10, 1.06, 1.06, 1.04), neck=1.04, head=.97, hand=1.03)
o = dict(skin='#ffe6d6', hair='#1c1c2a', eye=[('#06222e', '#0f7f8c', '#46dccb', '#e6fff6')], pupil='star', lw=1.3, bw=1.9, ir=1.12, lashc='#120e18')
c = Char9('shihab', b, o); put_face(c, s, o); h = Hair9(s, 3); h.strands(s); finish(c, s, h)
