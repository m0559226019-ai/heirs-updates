# guard, flight and new monsters in the real engine
from h import *
S=json.loads(PRO);S.update(lv=14,rk=2,q=20,eq=['pulse','snatch']);G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.6);G.shot('start')
ev("G.act('grd')");G.step(.25,60);print('guard',ev(f"[{D}hero().st,{D}hero().en,{D}hero().hp]"));G.shot('guard');ev("G.btn.grd=false");G.step(.4)
ev("G.mv.y=-1;G.act('chg')");G.step(1.4,60);print('fly',ev(f"[{D}hero().clip,{D}hero().p.y,{D}hero().v.length()]"));G.shot('fly1');ev("G.btn.chg=false")
G.step(1.0,60);G.shot('cruise');print(ev(f"[{D}hero().clip,{D}hero().p.y,{D}hero().v.length()]"));ev("G.act('dodge')");G.step(1.2,60);G.shot('boost');print(ev(f"[{D}hero().clip,{D}hero().p.y,{D}hero().v.length()]"));ev("G.mv.x=1;G.mv.y=-.3");G.step(.5,60);G.shot('bank');ev("G.btn.dodge=false;G.mv.x=0;G.mv.y=0");G.step(.4,60);G.shot('brake');print(ev(f"[{D}hero().clip]"));G.step(2,60);G.shot('hover');print(ev(f"[{D}hero().clip,{D}hero().v.length()]"))
print(G.err);G.sheet(cols=2,k=.75);G.end()
