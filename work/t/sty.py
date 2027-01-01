from h import *
import json,sys,cv2,numpy as np
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=9.5)
G=Game(1100,560,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s)})()")
for n,x,z,y,p in (('village',4,60,.35,.08),('field',0,150,2.6,.08),('tower',-470,95,1.0,.05)):
    G.g.evaluate("([x,z,y,p])=>{const D=G.rpg.dbg;D.put(x,z);D.look(y,p);for(let i=0;i<60;i++){D.clearMobs();for(const q of D.camps)q.t=1e15;G.once(1/30,false)}const h=D.hero();h.form=0;h.m.setForm(0)}",[x,z,y,p]);G.g.wait_for_timeout(2000);G.step(1,20)
    cam="const c=G.cam,h=G.rpg.dbg.hero(),q=Math.atan2(c.position.x-h.p.x,c.position.z-h.p.z);c.position.set(h.p.x+Math.sin(q-.25)*3.4,h.p.y+1.35,h.p.z+Math.cos(q-.25)*3.4);c.lookAt(h.p.x-Math.cos(q)*.7,h.p.y+1.5,h.p.z+Math.sin(q)*.7);c.fov=52;c.updateProjectionMatrix();c.updateMatrixWorld(true);"
    for k in range(4):
        G.shot(f'{n}{k}',js=f"(()=>{{{cam}G.comp.U.sty.value={k};G.comp.render()}})()")
print(G.err[:3],G.names if hasattr(G,'names') else '');G.sheet('/home/claude/work/t/sty.png',cols=4,k=.45);G.end()
