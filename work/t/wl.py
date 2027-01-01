from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1,wk=255,nk=1)
G=Game(844,390,lvl=2,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
for n,(x,z,ty) in {'a':(-440,-288,0),'b':(-477,-520,0),'c':(-404,-163,0),'d':(205,-670,0)}.items():
    for i,an in enumerate((0.3,2.4)):
        G.ev(f"(()=>{{const D=G.rpg.dbg;for(const c of D.camps)c.t=1e15;D.clearMobs();D.put({x}+Math.sin({an})*7,{z}+Math.cos({an})*7);D.look({an},.25)}})()");G.step(1,30);G.shot(n+str(i))
G.sheet('/home/claude/work/t/wl.png',cols=2,k=.8);G.end()
