from h import *
import json,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,wb=['kirin','fenix'],gt={},gf=[1],gv=1,egg={'n':10,'h':1})
G=Game(1100,500,lvl=2,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20);ev(f"{D}hero().inv=9e9")
ev(f"{D}openMap()");G.step(.5,20);time.sleep(1);G.shot('map');ev("document.getElementById('mapX').click()")
ev(D+'clearMobs()');ev(f"{D}put(36,74)");G.step(2,20);ev(f"{D}look(2.6,.05)");G.step(1.5,20);G.shot('gate');G.g.evaluate("()=>{G.rpg.dbg.toGalaxy()}")
for i in range(80):
    G.step(.2,6)
    if ev(f"!!{D}rmNow()"): break
    time.sleep(.5)
for b in ('a1','a2','a3','a4','b1','b2','b4'):
    o=ev(f"(()=>{{const o={D}galaxy().isles().find(o=>o.id==='{b}');return [o.x,o.z,o.r]}})()");ev(f"{D}put({o[0]+6},{o[1]+8})")
    for i in range(50):
        G.step(.2,20);time.sleep(.3)
        if ev(f"{D}mobs.length>0"): break
    G.step(.6,20);G.shot(b)
    for t in range(8):
        ev(f"(()=>{{const h={D}hero();h.inv=9e9;for(const m of {D}mobs)if(m.st!=='die'){{m.hp=1;m.al=9;h.p.set(m.p.x+m.r+.7,m.p.y,m.p.z);h.dir.set(-1,0,0);break}}}})()")
        for i in range(4): ev("G.act('hit')");G.step(.3,20)
    G.step(4,20);print(b,ev(f"JSON.stringify([{D}save().gn,{D}save().gf,{D}mobs.length])"))
print(G.err);G.sheet(cols=3,k=.6);G.end()
