from h import *
import sys
sk=sys.argv[1] if len(sys.argv)>1 else 'dbreath'
S=json.loads(PRO);S.update(q=100,act={},lv=74,rk=6,form=4,fl=1,wk=30,lk=['dbreath','karm','wamid'],eq=['karm','wamid','dbreath'],wb=['kirin','fenix','draco'],ka=1,gv=1,egg={'n':0},gl=0)
G=Game(844,390,lvl=2,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(300,60);G.E9=0})()")
G.g.evaluate("async()=>{const c=await import('./cast.js'),m=await import('./mobs.js');await c.need(['draco','fenix',m.mobModel('golem')])}")
for i in range(5): G.step(1.2,30);G.g.wait_for_timeout(500)
ev("(()=>{const D=G.rpg.dbg,h=D.hero();D.spawnMob({x:h.p.x+2,z:h.p.z-13,r:'desert',ks:['golem'],n:1,lv:80,tmp:'co',on:true,t:0},0);const m=D.mobs.at(-1);m.mx=m.hp=1e7;m.p.set(h.p.x+2,h.p.y,h.p.z-13);m.al=99;h.dir.set(0,0,-1);D.look(0,.2);window.__m=m})()");G.step(.2,30)
hp0=ev("__m.hp");ev(f"G.rpg.dbg.cast('{sk}')");print(ev("[G.rpg.dbg.hero().st,G.rpg.dbg.hero().sk]"))
t=0
for T in (.35,.8,1.25,1.5,2.0,2.7):
    G.step(T-t,30);t=T;G.shot(f'{T}')
G.step(2,30);print(sk,'power x',round((hp0-ev("__m.hp"))/ev("(()=>{const s=G.rpg.save();return 1})()")),'st',ev("G.rpg.dbg.hero().st"),G.err)
G.sheet(f'/home/claude/work/t/drg_{sk}.png',2,1);G.end()
