from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
G=Game(1000,640,lvl=1,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(6,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s)})()")
gy=ev("(()=>{const D=G.rpg.dbg,h=D.hero();for(const c of D.camps)c.t=1e15;D.clearMobs();h.p.set(7,D.LY(7,46),46);return D.LY(0,40)})()");G.step(1,30)
for v in ([5,gy+4,51,-1,gy+2.6,38,48],[-8,gy+3.5,49,2,gy+2.6,37,52]):
    ev(f"window.FC={json.dumps(v)}");G.shot('s')
G.sheet('/tmp/p10/seal.png',cols=2,k=.75);print(G.err[:3]);G.end()
