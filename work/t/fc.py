# free camera: fc.py HOUR out '[[x,y,z, tx,ty,tz],...]' [lvl] [W H]
from h import *
import json,sys,time
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=float(sys.argv[1]))
W,H=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (1280,640)
G=Game(W,H,lvl=int(sys.argv[4]) if len(sys.argv)>4 else 0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s)})()")
for v in json.loads(sys.argv[3]):
    ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();G.rpg.save().hr={sys.argv[1]};for(const c of D.camps)c.t=1e15;D.clearMobs();h.p.x={v[3]};h.p.z={v[5]};h.p.y=D.LY({v[3]},{v[5]});h.v.set(0,0,0);h.form=0;h.m.setForm(0)}})()");G.step(5,30)
    ev(f"window.FC={json.dumps(v)}");G.shot('v')
G.sheet(sys.argv[2],cols=int(os.environ.get('COLS','2')),k=.75);print(ev("JSON.stringify([G.rn.info.memory])"),G.err[:4]);G.end()
