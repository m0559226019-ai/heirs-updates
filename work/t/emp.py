from h import *
import json,time,sys
S=json.loads(PRO);S.update(q=999,act={},lv=66,rk=6,form=4,fl=1,wb=['kirin','fenix','draco','malik'],lk=['karm','sword'],eq=[None,'karm','sword'],ka=1,gv=1,gf=[1,2,3,4],gn=['a1','a2','a3','b4','b1','b2'],up=dict(a=18,h=16,e=12,s=12))
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
ev("G.rpg.save().q=G.rpg.dbg.MAIN.length;void G.rpg.dbg.toGalaxy()")
for i in range(60):
    G.g.wait_for_timeout(500);G.step(.1,20)
    if ev("!!(G.rpg.dbg.rm()&&G.rpg.dbg.rm().on)") and not ev("document.getElementById('load').hidden===false"): break
G.g.wait_for_timeout(1500);G.step(2,30)
print(ev("(()=>{const g=G.rpg.dbg.galaxy(),o=g.isles().find(o=>o.id==='emp');return JSON.stringify([o.off,g.veil.visible,o.x,o.y,o.z,o.fw])})()"),G.err)
