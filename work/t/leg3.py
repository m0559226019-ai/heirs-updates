# close looks at a legend: leg3.py names  (whole body, face, back)
from h import *
import sys
L=sys.argv[1:]
G=Game(1000,620,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30);ev(f"{D}save().hr=10");ev(f"{D}put(-150,60)")
G.g.evaluate("""async l=>{const {need}=await import('./cast.js');await need(l)}""",L)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
VW={'king':[(1.1,1.0,2.9,0,1.05,0),(.22,1.88,1.0,0,1.84,0),(-1.3,1.5,-2.6,0,1.1,0)],'kirin':[(3.6,.55,3.6,.1,2.0,.1),(1.2,2.7,2.9,0,2.3,1.1),(-4.4,2.6,-3.4,0,1.6,0)],'fenix':[(-2.6,.6,5.2,.2,2.4,0),(.8,3.2,2.4,0,3.0,.6),(-3.6,3.6,-4.2,0,2.2,0)],'draco':[(4.0,1.0,4.0,0,2.1,-.3),(1.5,2.0,3.6,0,2.35,1.3),(5.5,3,-2.4,0,2.0,-1.2)],'malik':[(1.5,.7,4.6,0,2.0,0),(.55,2.75,2.1,0,2.70,.5),(-2.6,2.6,-3.6,0,1.9,0)]}
for k in L:
    ev(D+'clearMobs()')
    ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();D.spawnMob({{x:h.p.x,z:h.p.z-14,r:'valley',beast:'{'malik' if k=='king' else k}',ks:['{'malik' if k=='king' else k}'],n:1,lv:20,nm:'x',tmp:'t',on:true,t:0}},0);const m=D.mobs.at(-1);m.p.set(h.p.x+1,0,h.p.z-{33 if k=='king' else 15});m.dir.set(.45,0,1).normalize();m.st='stun';m.t=-99;}})()")
    ev(f"{D}look(0,.08)");G.step(3.2,20);ev(hide);ev(f"for(const m of {D}mobs){{m.st='idle';m.t=0;m.cd=99;m.R=0;m.atk='x'}}")
    if k=='king':
        ev(D+'hero().inv=999');G.step(1.2,20)
    for i,v in enumerate(VW[k]+([(1.0,.6,3.4,0,1.2,0),(.3,1.75,1.5,0,1.72,0)] if k=='king' else [])):
        if i==3: ev(f"for(const m of {D}mobs)m.big&&m.m.rage()");G.step(1.6,24);ev(hide)
        G.shot(k+str(i),js=f"(()=>{{const c=G.cam,m=G.rpg.dbg.mobs.find(m=>m.big),r=m.m.root;r.updateMatrixWorld(true);const V=(x,y,z)=>r.localToWorld(c.position.clone().set(x,y,z)),a=V({v[0]},{v[1]},{v[2]}),b=V({v[3]},{v[4]},{v[5]});c.position.copy(a);c.lookAt(b);c.fov=48;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()}})()")
G.sheet(k=1);print(G.err);G.end()
