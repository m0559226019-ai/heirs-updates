"""python3 anim.py OUT : strips of frames of every move"""
import sys, json, cv2, numpy as np
from lab import *
n = 'kirin'; webp(n); g = lab(460, 400); g.evaluate(f"put('{n}',1)"); g.evaluate("(async()=>{const K=await import('./beastrig.js');window.K=K.kirinRig(R);window.pz=0;window.tk=(o,dt,v)=>{pz+=v*dt;R.root.position.z=pz;GF.GX.time.value+=dt;window.K.step({st:'',k:0,atk:'slam',dt,root:R.root,U:R.mat.uniforms,...o});};})()"); g.wait_for_function('!!window.tk')
def run(sec, js, v=0, fps=30): g.evaluate(f"(()=>{{for(let i=0;i<{int(sec * fps)};i++){{const t=i/{fps};tk({js},1/{fps},{v});}}}})()")
def pic(y=1.35, p=.05, d=15.5): z = g.evaluate('pz'); return snap(g, (y, p, d, 2.4, z - .7, 30))
rows = []; run(1.5, '{}'); rows.append([pic(), pic(.45, .02)] + [(run(.9, '{}'), pic())[1] for _ in range(3)])
run(1.5, '{}', 1.0); r = []; 
for _ in range(5): r.append(pic()); run(.17, '{}', 1.0)
rows.append(r); run(1.5, '{}', 5.2); r = []
for _ in range(5): r.append(pic()); run(.10, '{}', 5.2)
rows.append(r)
for atk, W in (('slam', 1.0), ('gallop', .8), ('leap', .7), ('storm', 1.0)):
    run(1.2, '{}'); r = []
    for k in (.45, 1.): run(W * .5, f"{{st:'wind',atk:'{atk}',k:Math.min(1,({k}-.5)+t/{W})}}"); r.append(pic())
    for q in (.13, .22, .35): run(q, f"{{st:'strike',atk:'{atk}'}}", 6 if atk == 'gallop' else 0); r.append(pic())
    rows.append(r)
run(1, '{}'); r = []
for q in (.12, .2): run(q, "{st:'hurt'}"); r.append(pic())
run(.5, '{}')
for q in (.25, .55, 1.4): run(q, "{st:'die'}"); r.append(pic())
rows.append(r); cv2.imwrite(sys.argv[1], cv2.vconcat([cv2.hconcat(r) for r in rows]), [1, 85])
