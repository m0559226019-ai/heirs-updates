from h import *
import sys
S=json.loads(PRO);S.update(lv=14,rk=2,q=5,eq=['pulse','snatch'],gl=900,sv=3,fl=1);G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.4)
th=sys.argv[1];rooms=sys.argv[2]
ev(f"(()=>{{const q={D}MAIN[{D}save().q];q.s=[{{k:'dive',at:'nag3',th:'{th}',rooms:'{rooms}',boss:'thorn',h:'ادخل الذكرى',l:[[['star','هنا بدأ كلّ شيء.'],['me','أين نحن؟']]]}},{{k:'go',at:'pass',h:'y'}}];{D}save().act.m={{s:0,c:0}};{D}save().tr='m';}})()")
ev(f"void {D}dive('m',{D}cur('m'))")
for i in range(40):
    G.g.wait_for_timeout(200);G.step(.05)
    if ev(f"!!{D}rm()&&!G.rpg.busy()"): break
# walk toward the goal like a player: turn the camera to it and push the stick
def walk(sec,atk=False,n=0):
    for i in range(int(sec/.2)):
        ev(f"(()=>{{const g={D}realm.goal(),h={D}hero();if(g){{const y=Math.atan2(h.p.x-g.x,h.p.z-g.z);{D}look(y,.2);}}G.mv.y=-1;h.hp=100;}})()");G.step(.2)
    ev("G.mv.y=0")
G.step(.8);G.shot('a');walk(2.4);G.shot('b');G.step(1);print(ev(f"JSON.stringify([{D}hero().p.toArray(),G.cam.position.toArray(),{D}mobs.length,{D}realm.hud()])"));G.shot('c')
ev(f"{D}mobs.forEach(m=>m.hp=1)");
for k in range(30): ev(f"(()=>{{const m={D}mobs.find(m=>m.st!=='die');{D}hero().hp=100;if(m){{{D}hero().p.set(m.p.x+1.6,m.p.y,m.p.z);{D}mobs.forEach(m=>m.hp=1);G.act('hit')}}}})()");G.step(.2)
G.step(1);print(ev(f"{D}realm.hud()"));walk(1.8);G.shot('d');walk(2);G.shot('e');G.step(1);G.shot('f')
print(G.err);G.sheet(cols=2,k=.8);G.end()
