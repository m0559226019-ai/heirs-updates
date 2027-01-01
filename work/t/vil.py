# the village as the game draws it: vil.py HOURS [out]
from h import *
import json,sys,time
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255)
hrs=[float(x) for x in sys.argv[1].split(',')];out=sys.argv[2] if len(sys.argv)>2 else 'z.png';lvl=int(sys.argv[3]) if len(sys.argv)>3 else 0
V=json.loads(sys.argv[4]) if len(sys.argv)>4 else [[0,22,0],[0,-14,3.14],[-20,20,-2.4],[-30,60,-2.4]]
G=Game(1280,640,lvl=lvl,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(6,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s)})()")
print(ev("Object.keys(G.rpg.dbg).join()"))
for hr in hrs:
    for x,z,yaw,*r in V:
        pt=r[0] if r else .12
        ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();G.rpg.save().hr={hr};for(const c of D.camps)c.t=1e15;D.clearMobs();h.p.x={x}+0;h.p.z={z}+40;h.v.set(0,0,0);D.look({yaw},{pt});}})()");G.step(1.5,30);G.shot(f'{hr}_{yaw}')
G.sheet(out,cols=2,k=.75);print(ev("JSON.stringify(G.rn.info.render)"),G.err[:4]);G.end()
