"""python3 anim2.py OUT NAME at_y dist yaw atk1,atk2 [speed] : strips of a beast's moves through the game's own rig"""
import sys, json, cv2, numpy as np
from lab import *
out, n, ty, d, yaw, atks = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6].split(','); v = float(sys.argv[7]) if len(sys.argv) > 7 else 2.; opt = sys.argv[8] if len(sys.argv) > 8 else '{}'; webp(n); g = lab(400, 350); print(g.evaluate(f"put('{n}',1,{opt})"))
g.evaluate("(async()=>{await import('./beastrig.js');await import('./bugrig.js');window.K=TT.RIGS['%s'](R);window.pz=0;window.fl={gl:0,bank:0,tempo:1};window.tk=(o,dt,v)=>{pz+=v*dt;R.root.position.z=pz;GF.GX.time.value+=dt;window.K.step({st:'',k:0,atk:'slam',dt,root:R.root,U:R.mat.uniforms,fly:fl,mv:v?1:0,...o});};})()" % n); g.wait_for_function('!!window.tk')
def run(sec, js, v=0, fps=30): g.evaluate(f"(()=>{{for(let i=0;i<{max(1, int(sec * fps))};i++){{const t=i/{fps};tk({js},1/{fps},{v});}}}})()")
def pic(y=yaw, p=.06): z = g.evaluate('pz'); return snap(g, (y, p, d, ty, z - .3, 30))
rows = []; run(1.5, '{}'); rows.append([pic(), pic(.35, .02)] + [(run(.35, '{}'), pic())[1] for _ in range(4)]); run(1.5, '{}', v); r = []
for _ in range(6): r.append(pic()); run(.13, '{}', v)
rows.append(r)
for a in atks:
    run(1.1, '{}'); r = []
    for k in (.5, 1.): run(.4, f"{{st:'wind',atk:'{a}',k:Math.min(1,({k}-.5)+t/.8)}}"); r.append(pic())
    for q in (.10, .14, .22, .35): run(q, f"{{st:'strike',atk:'{a}'}}"); r.append(pic())
    rows.append(r)
run(.8, '{}'); r = []
for q in (.1, .15): run(q, "{st:'hurt'}"); r.append(pic())
run(.6, '{}')
for q in (.3, .4, .5, .6): run(q, "{st:'die'}"); r.append(pic())
rows.append(r); cv2.imwrite(out, cv2.vconcat([cv2.hconcat(r) for r in rows]), [1, 84])
