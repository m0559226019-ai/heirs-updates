"""python3 sheet.py OUT 'name|yaw,pitch,dist,ty,tz,fov|{opts}' ...: many models, one picture each, in the real shader"""
import sys; from lab import *
I = []; g = lab(620, 620); g.evaluate('window.R=null')
for a in sys.argv[2:]:
    n, v, *o = a.split('|'); webp(n); g.evaluate("R&&sc.remove(R.root)"); g.evaluate(f"put('{n}',1,{o[0] if o else '{}'})"); I.append(snap(g, tuple(map(float, v.split(',')))))
c = 4 if len(I) > 4 else len(I)
while len(I) % c: I.append(I[0] * 0)
cv2.imwrite(sys.argv[1], cv2.vconcat([cv2.hconcat(I[i:i + c]) for i in range(0, len(I), c)]), [1, 88])
