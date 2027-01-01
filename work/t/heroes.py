from h import *
import json,cv2
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=60,act={},lv=17,rk=3,form=1,wk=0,eq=['pulse','snatch'],rl=None)
G=Game(780,360,lvl=1,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(1,20);ev(f"{D}put(-150,60)");G.step(1,20)
hs=ev("G.rpg.heroes?G.rpg.heroes():null");print(hs)
out=[]
for id in ('saqr','nowara','sakhr','kusuf','shihab'):
    G.g.evaluate(f"async()=>{{try{{await (G.need?G.need(['{id}']):0)}}catch(e){{}};{D}pickHero('{id}')}}");G.step(.5,20);ev(f"{D}hero().core=100");G.shot(id+'0')
    r=ev("G.rpg.shift(1)")
    for i in range(16): G.step(.5,20)
    G.shot(id+'1');print(id,r,ev(f"JSON.stringify([{D}hero().id,{D}hero().maxForm,{D}hero().form,{D}hero().core|0,{D}hero().st])"),G.err,flush=True)
G.sheet(cols=4,k=.55);G.end()
