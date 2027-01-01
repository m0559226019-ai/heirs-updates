# a memory from the first island to the last
from h import *
import sys
S=json.loads(PRO);S.update(lv=14,rk=2,q=5,eq=['pulse','snatch'],gl=900,sv=3,fl=1);G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.4)
th=sys.argv[1] if len(sys.argv)>1 else 'void';rooms=sys.argv[2] if len(sys.argv)>2 else 'fmjlgscb'
ev(f"(()=>{{const q={D}MAIN[{D}save().q];q.s=[{{k:'dive',at:'nag3',th:'{th}',rooms:'{rooms}',boss:'thorn',h:'ادخل الذكرى',l:[[['star','هنا بدأ كلّ شيء.'],['me','أين نحن؟']]],d:[['me','عدتُ.']]}},{{k:'go',at:'pass',h:'y'}}];{D}save().act.m={{s:0,c:0}};{D}save().tr='m';}})()")
G.step(.5);ev(f"(()=>{{const g={D}goal('m');{D}put(g.x+6,g.z+9);{D}look(Math.atan2(6,9),.1)}})()");G.step(1);G.shot('gate')
ev(f"void {D}dive('m',{D}cur('m'))")
for i in range(40):
    G.g.wait_for_timeout(200);G.step(.05)
    if ev(f"!!{D}rm()&&!G.rpg.busy()"): break
G.step(1.5);print('in',ev(f"JSON.stringify([!!{D}rm(),{D}hero().p.toArray().map(v=>v|0),{D}realm.hud()])"),G.err);G.shot('start')
for r in range(len(rooms)):
    g=ev(f"(()=>{{const g={D}realm.goal();if(!g)return null;{D}hero().p.set(g.x,g.y+.3,g.z);{D}hero().v.set(0,0,0);{D}hero().hp=100;return [g.x|0,g.y|0,g.z|0]}})()")
    for i in range(6): G.step(.2);G.g.wait_for_timeout(60)
    G.shot('r%d_%s'%(r,rooms[r]))
    for k in range(60):
        ev(f"(()=>{{const R={D}realm,g=R.goal();{D}hero().hp=100;{D}mobs.forEach(m=>{{if(m.st!=='die'){{m.hp=1;m.po=0;}}}});if(G.mode()==='talk')document.getElementById('talk').click();if(g&&{D}mobs.length){{const m={D}mobs.find(m=>m.st!=='die');if(m){{{D}hero().p.set(m.p.x+1.6,m.p.y,m.p.z);G.act('hit');}}}}else if(g){{{D}hero().p.set(g.x+1.2,Math.max({D}hero().p.y,g.y),g.z);G.act('hit');}}}})()");G.step(.15)
        c=ev(f"{D}realm.hud()")
        if '%d من'%(r+2) in c: break
        if rooms[r] in 's' and k==5: ev(f"{D}rm()&&0")
        if rooms[r]=='s' and k>8: break
        if rooms[r]=='c': ev("G.act('use')")
    print(rooms[r],g,c,G.err[:2]); 
    if rooms[r]=='s': ev(f"(()=>{{}})()");break
print(G.err);G.sheet(cols=3,k=.6);G.end()
