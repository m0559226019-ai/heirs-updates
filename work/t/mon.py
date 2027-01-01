from h import *
import sys
G=Game(1100,500,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
K=['ram','mush','crab','serp','hawk','ape','spid','mant'];L=['ramk','serpk','crabk','hawkk','shardk','apek','spidk','mantk']
w=sys.argv[1]
ev(f"{D}save().hr=10");ev(f"{D}put(-150,60)")
G.g.evaluate("""async()=>{const {need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');const l=[];for(const k of ['ram','mush','crab','serp','hawk','ape','spid','mant'])l.push(mobModel(k));for(const k in G.rpg.dbg.LORDS)l.push(mobModel(G.rpg.dbg.LORDS[k].m,k));await need(l)}""")
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
if w=='k':
    for a in (K[:4],K[4:]):
        ev(D+'clearMobs()')
        for i,k in enumerate(a):
            ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();D.spawnMob({{x:h.p.x,z:h.p.z,r:'valley',ks:['{k}'],n:1,lv:5,tmp:'t',on:true,t:0}},0);const m=D.mobs.at(-1);m.p.set(h.p.x+{(i-1.5)*2.9},0,h.p.z-6.5);m.dir.set(.15,0,1).normalize();m.st='down';m.t=-99;m.v.set(0,0,0);m.p.y=h.p.y}})()")
        ev(f"{D}look(0,.12)");G.step(.6,30);ev(hide)
        G.shot(a[0]);G.step(.35,30)
        ev(f"for(const m of {D}mobs){{m.st='wind';m.atk='slam';m.t=m.d.w*.9;m.R=0}}");G.step(.001,1000);G.shot(a[0]+'w')
else:
    for k in (sys.argv[2:] or L):
        ev(D+'clearMobs()')
        ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero(),q=D.camps.find(q=>q.beast==='{k}');D.spawnMob({{...q,x:h.p.x,z:h.p.z-14,tmp:'t',on:true,t:0}},0);const m=D.mobs.at(-1);m.p.set(h.p.x,0,h.p.z-13);m.dir.set(.3,0,1).normalize();m.st='stun';m.t=-99;}})()")
        ev(f"{D}look(0,.10)");G.step(.6,30);ev(hide);ev(f"for(const m of {D}mobs)m.st='chase'");G.shot(k)
G.sheet(k=.75,cols=2);print(G.err);G.end()
