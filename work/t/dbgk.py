from h import *
import json,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,wb=['kirin','fenix','draco','malik'],gf=[1,2,3,4],gv=1,rl='karm',gt={})
G=Game(600,340,lvl=3,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20)
ev(f"{D}put(-150,60)");G.step(1,20);ev(f"{D}hero().inv=9e9")
st=lambda:print(ev(f"[{D}hero().st,{D}hero().t.toFixed(2),{D}hero().sk,{D}hero().en|0,{D}hero().hp|0]"))
st();ev(f"{D}cast('karm')");st()
for i in range(8): G.step(.3,20);st()
ev(f"{D}cast('wamid')");st();G.step(.5,20);st();G.step(1.5,20);st();ev(f"{D}cast('dbreath')");st();G.step(.5,20);st();G.step(2,20);st();ev(f"{D}cast('azure')");G.step(1,20);st()
print(G.err);G.end()
