from h import *
import sys
G=Game(1000,560,lvl=0,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
ev(f"{D}save().hr=10");ev(f"{D}put(40,-20)")
G.g.evaluate("""async(l0)=>{const {need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');await need(l0.map(k=>mobModel(k)))}""",sys.argv[1:])
for k in sys.argv[1:]:
    ev(D+'clearMobs()')
    ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();D.spawnMob({{x:h.p.x,z:h.p.z,r:'valley',ks:['{k}'],n:1,lv:5,tmp:'t',on:true,t:0}},0);const m=D.mobs.at(-1);m.p.set(h.p.x+1.2,0,h.p.z-3);m.dir.set(.5,0,1).normalize();m.st='down';m.t=-99;}})()")
    ev(f"{D}look(0,.05)");G.step(.4,30);ev("document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'");ev(f"for(const m of {D}mobs){{m.st='chase';m.t=0;m.cd=99}}");ev(f"{D}hero().p.x-=2.4");G.step(.033,30);G.shot(k)
G.sheet(k=.8,cols=2);print(G.err);G.end()
