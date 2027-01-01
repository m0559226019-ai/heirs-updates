from h import *
import json,sys
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=2,fl=1,hr=float(sys.argv[2]) if len(sys.argv)>2 else 10)
G=Game(1280,600,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(1,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s)})()")
for n,x,z,y,p in (('village',14,62,.5,.10),('field',0,150,2.6,.10),('hero',0,150,2.6,.05),('port',118,470,3.6,.10),('desert',345,262,1.2,.10),('tower',-470,70,1.2,.08)):
    G.g.evaluate("([x,z,y,p])=>{const D=G.rpg.dbg;D.put(x,z);D.look(y,p);for(let i=0;i<30;i++){D.clearMobs();for(const q of D.camps)q.t=1e15;G.once(1/30,false)}}",[x,z,y,p]);G.g.wait_for_timeout(2500);G.step(1.5,20)
    js=None
    if n=='hero': js="(()=>{const c=G.cam,h=G.rpg.dbg.hero(),a=Math.atan2(h.dir.x,h.dir.z)+.5;c.position.set(h.p.x+Math.sin(a)*2.6,h.p.y+1.45,h.p.z+Math.cos(a)*2.6);c.lookAt(h.p.x,h.p.y+1.15,h.p.z);c.fov=42;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"
    G.shot(n,js=js)
print(G.err);G.sheet(sys.argv[1],cols=2,k=.62);G.end()
