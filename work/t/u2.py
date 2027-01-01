from h import *
G=Game(900,410);D='G.rpg.dbg.';G.world();G.step(.5)
G.ev(f"(()=>{{const q={D}camps.find(q=>q.r==='valley'&&q.ks.includes('hound')&&!q.beast);{D}save().lv=6;{D}put(q.x+5,q.z+5);{D}look(.8,.2)}})()")
for i in range(12): G.step(.4)
G.g.wait_for_timeout(1500);G.step(2.2)
print('mobs',G.ev(D+"mobs.length"))
near=f"(()=>{{const h={D}hero(),m={D}mobs.filter(m=>m.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p))[0];if(m){{h.p.set(m.p.x+2.6,m.p.y,m.p.z);{D}mobs.forEach(o=>o.hp=o.mx=4000);}}h.hp=100;return m?m.k:0}})()"
print(G.ev(near));log=[]
for k in range(6):
    G.ev("G.act('hit')");G.step(.12,60);G.shot('c%d'%k,None) if k in(0,2,4) else 0;G.step(.10,60);log.append(G.ev(f"[{D}hero().st,{D}hero().clip,{D}hero().combo]"))
print(log);G.step(.7);G.ev(near)
G.ev("G.act('hit')");G.step(.35,60);print('hold',G.ev(f"[{D}hero().st,{D}hero().clip,{D}hero().gr]"));G.step(.18,60);G.shot('launch');G.step(.2,60);print('up',G.ev(f"[{D}hero().st,{D}hero().clip,{D}hero().gr,{D}hero().p.y,{D}mobs.map(m=>[m.st,+(m.p.y).toFixed(1),m.gr])]"));G.ev("G.btn.hit=false")
for k in range(4): G.ev("G.act('hit')");G.step(.24,60);G.shot('air%d'%k) if k in(1,3) else 0;print(G.ev(f"[{D}hero().clip,+{D}hero().p.y.toFixed(1),{D}mobs.map(m=>[m.st,+(m.p.y).toFixed(1)]).slice(0,3)]"))
G.step(1);G.ev("G.act('chg')");G.step(.25);G.ev("G.btn.chg=false;G.act('chg')");G.step(.35);G.ev(f"{D}hero().p.y+=5;G.act('hit')");G.step(.3,60);G.shot('dive');G.step(.25,60);G.shot('pound');print(G.ev(f"[{D}hero().st,{D}hero().clip]"))
G.step(.8);G.ev("G.mv.y=0;G.act('dodge')");G.step(.2,60);G.shot('backflip');G.step(.6);G.ev("G.mv.x=1;G.act('dodge')");G.step(.12,60);G.shot('dash');G.step(1)
G.ev(f"{D}hero().hp=100;G.mv.x=0");print('hp',G.ev(f"{D}hero().hp"));print('err',G.err)
G.sheet(cols=3,k=.72)
import numpy as np
print('darkest frame mean',min(float(cv2.imread(f)[60:350,100:800].mean()) for f in G.names));G.end()
