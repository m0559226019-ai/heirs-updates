from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1,wk=0)
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
G.ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs()})()")
for n,(x,z,y,yaw) in enumerate([(-200,40,3,1.2),(150,120,6,2.6),(40,-60,14,.4)]):
    G.ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero(),w=D.wing;D.put({x},{z});for(let i=0;i<5;i++)G.once(.033,false);h.p.y+={y};w.start(h,false,'#fff');h.gr=false;w.lift=0;D.look({yaw},.22);G.mv.y=-1;for(let i=0;i<70;i++){{D.mo.bst={'true' if n==1 else 'false'};G.once(.033,false)}}}})()");G.shot('f%d'%n)
G.ev("G.rpg.dbg.wing.stop();G.mv.y=0");G.ev("G.rpg.dbg.put(20,30)");G.step(2,30);G.shot('town');G.sheet('/home/claude/work/t/look.png',2);print(G.err);G.end()
