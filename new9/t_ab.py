from view9 import *
ims = []
for k, fo in (('A', dict(skin='#ffe6d6', hair='#5a3a2a', eye=[('#2a120a', '#7a4420', '#c98a4a', '#ffe0b0')])), ('B', dict(skin='#ffe6d6', hair='#5a3a2a', eye=[('#0e2a1a', '#3f7a3c', '#a8d06a', '#eaffc0')])), ('C', dict(skin='#ffe6d6', hair='#5a3a2a', eye=[('#12304a', '#3478a8', '#8cd0ee', '#e6faff')]))):
    s = Base(k).use(); b = vb.Body(); fo = dict(fo, pupil='round'); c = Char9('t' + k, b, fo); put_face(c, s, fo); h = Hair9(s, 1); h.strands(s); P = finish(c, s, h, out='/tmp/t9'); head9(c, P, f'/tmp/{k}.png', (0, -.7, 3.14), sp=.95, dy=-.18, hc=('#3a2018', '#8a5a3c', '#e8c09a', '#b07a50')); ims.append(cv2.imread(f'/tmp/{k}.png')); print(k, len(s.hair), 'EX', s.EX, 'EY', s.EY, 'C', s.C, 'R', s.R, 'H', b.body.v[:, 1].max())
cv2.imwrite('/home/claude/c2.png', cv2.vconcat(ims))
