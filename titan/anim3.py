"""python3 anim3.py OUT 'NAME at_y dist yaw atk speed' ... : one strip for each beast"""
import sys; from lab import *
g = lab(300, 300); g.evaluate("window.R=null"); g.evaluate("(async()=>{await import('./beastrig.js');await import('./bugrig.js');window.fl={gl:0,bank:0,tempo:1};window.tk=(o,dt,v)=>{pz+=v*dt;R.root.position.z=pz;GF.GX.time.value+=dt;window.K.step({st:'',k:0,atk:'slam',dt,root:R.root,U:R.mat.uniforms,fly:fl,mv:v?1:0,...o});};})()"); g.wait_for_function('!!window.tk'); rows = []
for a in sys.argv[2:]:
    n, ty, d, yaw, atk, v = a.split(); ty, d, yaw, v = float(ty), float(d), float(yaw), float(v); webp(n); g.evaluate("R&&(sc.remove(R.root),R.free())"); g.evaluate(f"put('{n}',1,{{}})"); g.evaluate("window.K=TT.RIGS['%s'](R);window.pz=0" % n)
    def run(sec, js, v=0, fps=30): g.evaluate(f"(()=>{{for(let i=0;i<{max(1, int(sec * fps))};i++){{const t=i/{fps};tk({js},1/{fps},{v});}}}})()")
    def pic(): z = g.evaluate('pz'); return snap(g, (yaw, .06, d, ty, z - .2, 30))
    r = []; run(1.5, '{}'); r.append(pic()); run(1.5, '{}', v); r.append(pic()); run(.28, '{}', v); r.append(pic()); run(1, '{}'); run(.8, f"{{st:'wind',atk:'{atk}',k:Math.min(1,t/.7)}}"); r.append(pic())
    for q in (.10, .14, .2): run(q, f"{{st:'strike',atk:'{atk}'}}"); r.append(pic())
    run(1, '{}'); run(.12, "{st:'hurt'}"); r.append(pic()); run(.6, '{}')
    for q in (.5, .8): run(q, "{st:'die'}"); r.append(pic())
    rows.append(cv2.hconcat(r))
cv2.imwrite(sys.argv[1], cv2.resize(cv2.vconcat(rows), None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA), [1, 84])
