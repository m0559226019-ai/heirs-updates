# every new kind of deed, once: escort, stealth, hunt, defence, a memory with every room
from h import *
import sys
S=json.loads(PRO);S.update(lv=14,rk=2,q=5,eq=['pulse','snatch'],gl=900,sv=3,fl=1);G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.6)
ev(D+"openMap()");G.shot('map');ev("document.getElementById('mapX').click()")
def steps(js): ev(f"(()=>{{const q={D}MAIN[{D}save().q];q.s={js};{D}save().act.m={{s:0,c:0}};{D}save().tr='m';}})()")
what=sys.argv[1] if len(sys.argv)>1 else 'all'
if what in('all','esc'):
    steps("[{k:'esc',n:'omran',a:'nag3',at:'oldtree',h:'x',w:[['shard','hound']],d:[['omran','الطريق طويل يا شهاب.'],['me','وأنت بطيء.']]},{k:'go',at:'pass',h:'y'}]")
    for i in range(12): G.step(.25);G.g.wait_for_timeout(60)
    print('esc',ev(f"JSON.stringify([{D}run.m&&[{D}run.m.i,{D}run.m.go,{D}run.m.w.p.toArray().map(v=>v|0)],{D}goal('m')&&{D}goal('m').toArray().map(v=>v|0)])"))
    ev(f"(()=>{{const w={D}run.m.w.p;{D}hero().p.set(w.x+3,w.y,w.z+3);}})()")
    for i in range(10): G.step(.5);ev(f"(()=>{{const w={D}run.m;if(w&&w.w){{{D}hero().p.set(w.w.p.x+3,w.w.p.y,w.w.p.z+3);{D}mobs.forEach(m=>m.hp=1)}}}})()")
    G.shot('escort');print('esc2',ev(f"JSON.stringify({D}run.m&&[{D}run.m.i,{D}run.m.P.length,{D}run.m.amb,{D}run.m.w.hp,{D}mobs.length])"),G.err)
if what in('all','hunt'):
    steps("[{k:'hunt',m:'golem',at:'oldtree',nm:'جامع الصدى',h:'اصطد جامع الصدى',n:2},{k:'go',at:'pass',h:'y'}]");G.step(.3)
    ev(f"(()=>{{const g={D}goal('m');{D}put(g.x+9,g.z+3);}})()")
    for i in range(8): G.step(.25);G.g.wait_for_timeout(80)
    G.step(.8);G.shot('hunt');print('hunt',ev(f"JSON.stringify({D}mobs.map(m=>[m.k,m.nm,m.hp|0,m.st]))"),G.err)
if what in('all','def'):
    steps("[{k:'wave',def:1,at:'nag3',w:[['shard','hound'],['hound']],c:2,h:'احمِ الحجر'},{k:'go',at:'pass',h:'y'}]");ev(D+"put(2,52)")
    for i in range(10): G.step(.3);G.g.wait_for_timeout(40)
    G.shot('defend');print('def',ev(f"JSON.stringify([{D}run.m&&{D}run.m.o&&{D}run.m.o.hp,{D}mobs.length,document.getElementById('rft').textContent])"),G.err)
print(G.err);G.sheet(cols=2,k=.75);G.end()
