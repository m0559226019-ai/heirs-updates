from h import *
G=Game(1280,600,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');G.world();G.step(1,30)
L=ev(f"{D}MAIN.flatMap(q=>q.s.filter(t=>t.k==='dive').map(t=>[q.id,t])).filter((x,i)=>i%4===0).slice(0,4).length")
for i in range(L):
    ev(f"(()=>{{const x={D}MAIN.flatMap(q=>q.s.filter(t=>t.k==='dive').map(t=>[q.id,t])).filter((x,i)=>i%4===0)[{i}];{D}save().act[x[0]]=Object.assign({{}},Object.values({D}save().act)[0]||{{}},{{c:0,s:0}});{D}save().lv=30;void {D}dive(x[0],x[1])}})()")
    for _ in range(12): G.g.wait_for_timeout(250);G.step(.3,20)
    G.shot('dv%d'%i);print(i,ev(f"!!{D}rm()"));ev(f"{D}leave()")
    for _ in range(12): G.g.wait_for_timeout(250);G.step(.3,20)
G.sheet(k=.7);print(G.err);G.end()
