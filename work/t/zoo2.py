# every other beast in one look: zoo.py names
from h import *
import sys
L=sys.argv[1:]
G=Game(900,900,lvl=0,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30);ev(f"{D}save().hr=10");ev(f"{D}put(-150,60)")
G.g.evaluate("""async l=>{const {need}=await import('./cast.js');await need(l)}""",[{"shard":"imp"}.get(k,k) for k in L if k not in ("thorn","sand","tide","warden","titan","eater")])
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
GI=['thorn','sand','tide','warden','titan','eater']
G.g.evaluate("""async()=>{const {need}=await import('./cast.js');await need(['sandq','thorn','tide','warden','titan','eater'])}""")
for k in L:
    print(k,flush=True);ev(D+'clearMobs()')
    ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();D.spawnMob({{x:h.p.x,z:h.p.z-9,r:'valley',{('beast:"'+k+'",ks:["golem"]') if k in GI else 'ks:["'+k+'"]'},n:1,lv:20,nm:'x',tmp:'t',on:true,t:0}},0);const m=D.mobs.find(m=>m.cp.nm==='x');m.p.set(h.p.x+1,0,h.p.z-9);m.dir.set(.6,0,1).normalize();m.st='stun';m.t=-99;}})()")
    G.step(.5,30);ev(hide);ev(f"for(const m of {D}mobs){{m.st='chase';m.t=0;m.cd=99}}")
    G.shot(k,js="(()=>{const c=G.cam,m=G.rpg.dbg.mobs.find(m=>m.cp.nm==='x'),r=m.m.root;r.updateMatrixWorld(true);const b=new (c.position.constructor)(),mn=b.clone().setScalar(1e9),mx=b.clone().setScalar(-1e9);for(const k in m.m.A.by){m.m.A.by[k].getWorldPosition(b);mn.min(b);mx.max(b)}const C=mn.clone().add(mx).multiplyScalar(.5),R=mx.distanceTo(mn)*.66+.9;c.position.set(C.x+R*.75,C.y+R*.2,C.z+R*1.1);c.lookAt(C.x,C.y,C.z);c.fov=46;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()")
G.sheet(cols=3,k=.8);print(G.err);G.end()
