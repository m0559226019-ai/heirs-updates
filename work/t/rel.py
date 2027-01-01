# pictures of the eight arts: rel.py ids
from h import *
import json,sys
S=json.loads(PRO);S.update(q=60,lv=40,rk=5,sh=[0,1,2,3],wb=['ramk','serpk','crabk','hawkk','shardk','apek','spidk','mantk'],rl='sword',form=3)
W=dict(horn=[.25,.55,.68],coils=[.3,.55,.9],bast=[.15,.5],wings=[.35,.8],sword=[.35,.7,.86,1.0],ava=[.4,.75,.95],web=[.3,.7,.92],reap=[.4,.9,1.3])
ids=sys.argv[1:] or list(W);G=Game(900,410,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
ev(f"{D}save().hr=10");ev(f"for(const q of {D}camps)q.t=1e15");ev(f"{D}put(-150,60)")
G.g.evaluate("""async()=>{const {need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');await need([mobModel('golem'),mobModel('hound')])}""")
for k in ids:
    ev(D+'clearMobs()');ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();h.en=100;h.hp=100;h.core=50;D.save().rl='{k}';for(const c in D.cds)D.cds[c]=0;for(let i=0;i<4;i++){{D.spawnMob({{x:h.p.x,z:h.p.z,r:'valley',ks:['hound'],n:1,lv:60,tmp:'t',on:true,t:0}},0);const m=D.mobs.at(-1);m.p.set(h.p.x+(i-1.5)*2.2,h.p.y,h.p.z-7-(i%2)*2);m.st='down';m.t=-3}}h.dir.set(0,0,-1)}})()")
    ev(f"{D}look(.35,.14)");G.step(.3,30);ev(f"{D}acts.s3()");t=0
    for w in W[k]:
        G.step(w-t,60,);t=w;G.shot(k+str(w))
    G.step(1.6,30);print(k,ev(f"[{D}hero().st,{D}mobs.map(m=>+(m.hp/m.mx).toFixed(2)),{D}cds.{k}]"))
G.sheet(k=.75,cols=3);print(G.err);G.end()
