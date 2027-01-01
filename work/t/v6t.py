from h import *
import sys
S=json.loads(PRO);S.update(lv=14,rk=2,q=5,eq=['pulse','snatch'],gl=900,sv=3,fl=1);G=Game(500,240,lvl=3,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.4)
ev(f"(()=>{{const q={D}MAIN[{D}save().q];q.s=[{{k:'dive',at:'nag3',th:'star',rooms:'fjm',boss:'thorn',h:'x',l:[]}},{{k:'go',at:'pass',h:'y'}}];{D}save().act.m={{s:0,c:0}};}})()")
ev(f"void {D}dive('m',{D}cur('m'))")
for i in range(40):
    G.g.wait_for_timeout(200);G.step(.05)
    if ev(f"!!{D}rm()&&!G.rpg.busy()"): break
for i in range(9):
    ev(f"(()=>{{const g={D}realm.goal(),h={D}hero();const y=Math.atan2(h.p.x-g.x,h.p.z-g.z);{D}look(y,.2);G.mv.y=-1;h.hp=100;}})()");G.step(.25)
    print(ev(f"(()=>{{const h={D}hero(),r=h.m.root.position;return [h.p.y.toFixed(2),r.y.toFixed(2),{D}realm.y(h.p.x,h.p.z).toFixed(2),h.gr,h.dp&&h.dp.toFixed(2),h.st,h.clip,h.run&&h.run.toFixed(1)]}})()"))
ev("G.mv.y=0");G.step(1);print(ev(f"(()=>{{const h={D}hero(),r=h.m.root.position;return [h.p.y.toFixed(2),r.y.toFixed(2),{D}realm.y(h.p.x,h.p.z).toFixed(2),h.gr,h.dp&&h.dp.toFixed(2),h.m.by.hips.position.y.toFixed(2),h.m.pl&&h.m.pl.map(v=>+v.toFixed(2)),{D}realm.dbg&&{D}realm.dbg()]}})()"))
G.end()
