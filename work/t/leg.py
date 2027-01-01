# the four legends: leg.py [wind|strike|''] names
from h import *
import sys
w=sys.argv[1];L=sys.argv[2:] or ['kirin','fenix','draco','malik']
G=Game(1100,620,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30);ev(f"{D}save().hr=10");ev(f"{D}put(-150,60)")
G.g.evaluate("""async l=>{const {need}=await import('./cast.js');await need(l)}""",L)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
for k in L:
    ev(D+'clearMobs()')
    ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();D.spawnMob({{x:h.p.x,z:h.p.z-14,r:'valley',beast:'{k}',ks:['{k}'],n:1,lv:20,nm:'x',tmp:'t',on:true,t:0}},0);const m=D.mobs.at(-1);m.p.set(h.p.x+1,0,h.p.z-15);m.dir.set(.45,0,1).normalize();m.st='stun';m.t=-99;}})()")
    ev(f"{D}look(0,.08)");G.step(.6,30);ev(hide)
    ev(f"for(const m of {D}mobs){{m.st='{w or 'chase'}';m.t=m.d.w*.9;m.cd=99;m.R=0;m.atk='x'}}");G.shot(k)
G.sheet(k=.85);print(G.err);G.end()
