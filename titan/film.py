"""python3 film.py OUT name 'clip|speed|t0|t1' ... : strips of a person's moves"""
import sys; from lab import *; import glob; [webp(os.path.basename(f)[:-6]) for f in glob.glob(O + '/g_*_c.png')]
from chars import people
g = people(300, 330); n = sys.argv[2]; g.evaluate(f"who('{n}','rest')"); rows = []
if sys.argv[3] == 'list': print(g.evaluate("CS.clipNames().join(' ')")); sys.exit()
for a in sys.argv[3:]:
    c, sp, t0, t1 = a.split('|'); sp, t0, t1 = float(sp), float(t0), float(t1); r = []; N = 8
    g.evaluate(f"(()=>{{AC.play('{c}',1);window.tt=0;for(let i=0;i<30;i++){{AC.pose({t0 if sp == 0 else 0}*0+({'0' if sp == 0 else 'i/30'}),1/30,{sp});AC.cloth(1/30);}}}})()")
    for k in range(N):
        t = t0 + (t1 - t0) * k / (N - 1); g.evaluate(f"(()=>{{const e={t};let f=window.tt;while(f<e-1e-4){{f=Math.min(e,f+1/60);AC.pose(f,1/60,{sp});AC.cloth(1/60);GF.GX.time.value+=1/60;}}window.tt=e;AC.root.updateMatrixWorld(true);}})()"); r.append(snap(g, (.9, .05, 5.4, .95, 0, 28)))
    rows.append(cv2.hconcat(r))
cv2.imwrite(sys.argv[1], cv2.vconcat(rows), [1, 84])
