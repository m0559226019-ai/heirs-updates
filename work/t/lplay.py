from h import *
import json,sys,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,gf=[1,2,3,4],gv=1,gt={},wb=['kirin','fenix'],egg={'n':10,'h':1})
G=Game(1100,500,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
NEAR=float(os.environ.get('NEAR','34'))
P={'kirin':(-600,330),'fenix':(-430,-560)}
def fight(tag,n=5):
    ev(f"{D}hero().inv=9e9")
    for i in range(n):
        ev("G.mv.y=-1");G.step(.35,24);ev("G.mv.y=0")
        for k in range(5): ev("G.act('hit')");G.step(.28,24);ev(f"{D}hero().inv=9e9;{D}hero().hp=100")
        G.shot(f'{tag}{i}')
for k in sys.argv[1:]:
    if k in P:
        ev(f"{D}put({P[k][0]+4},{P[k][1]+NEAR})");ev(f"{D}look(0,.1)")
        for i in range(20): G.step(.2,20);time.sleep(.4)
        G.shot(k+'far');fight(k,4)
    else:
        if not ev(f"!!{D}rmNow()"):
            ev(D+'clearMobs()');ev(f'{D}put(36,74)');G.step(1.5,20);G.g.evaluate("()=>{G.rpg.dbg.toGalaxy()}")
            for i in range(80):
                G.step(.2,6)
                if ev(f"!!({D}rmNow())"): break
                time.sleep(.5)
        o=ev(f"(()=>{{const o={D}galaxy().isles().find(o=>o.id==='{k}');return [o.x,o.z,o.r]}})()");ev(f"{D}put({o[0]+(-16+NEAR if k=='malik' else 0)},{o[1]+(0 if k=='malik' else NEAR)})");ev(f"{D}look({1.57 if k=='malik' else 0},.1)")
        for i in range(24): G.step(.2,20);time.sleep(.4)
        G.shot(k+'far');fight(k,4)
G.sheet(cols=3,k=.6);print(G.err);G.end()
