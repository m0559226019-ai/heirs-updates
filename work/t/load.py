from h import *
import time
G=Game(640,320,lvl=1,save=PRO,init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);t=time.time();G.world();print('world in',int(time.time()-t));G.step(3,30)
for h,n in ((10,'d'),(22,'n')):
    G.ev(f"(()=>{{const D=G.rpg.dbg;for(const c of D.camps)c.t=1e15;D.clearMobs();D.save().hr={h};D.put(30,-25);D.look(2.4,.18)}})()");G.step(1.5,20);G.shot(n)
G.sheet('/home/claude/work/ground.png',cols=2,k=1);print('ERR',G.err[:5]);G.end()
