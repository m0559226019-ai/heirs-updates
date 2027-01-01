from h import *
import json
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=200,act={},lv=58,rk=7,form=4,wk=31,eq=['pulse','zero'],up=dict(a=20,h=16,e=12,s=12))
G=Game(500,260,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}clearMobs()");G.step(3,10)
for fm in (1,2,3,4):
    for nm,st in (('stand',0),('walk',.4),('run',1)):
        ev(f"G.cfg.rn={int(nm=='run')};{D}hero().form={fm};{D}hero().m.setForm({fm});{D}hero().core=100;G.mv.x={st}");G.step(.5,20);a=ev(f"{D}hero().core");G.step(3,20);r=(a-ev(f"{D}hero().core"))/3;print(fm,nm,'rate',round(r,2),'lasts',round(100/r) if r>0 else '-',end=' | ')
    print()
print(G.err);G.end()
