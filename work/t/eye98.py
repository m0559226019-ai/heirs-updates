from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=80,rk=6,form=4,fl=1,wk=30,lk=['karm','wamid','dbreath','dawn','vthunder','bthunder','sunfall','winter','mount','gale','hour'],eq=['vthunder','wamid','dbreath'],wb=['kirin','fenix','draco'],ka=1,gv=1,hv=1,egg={'n':10,'h':1},gl=0)
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(300,60)})()")
G.g.evaluate("async()=>{const c=await import('./cast.js'),m=await import('./mobs.js');await c.need(['draco',m.mobModel('golem')])}")
for i in range(5): G.step(1.2,30);G.g.wait_for_timeout(300)
ev("(()=>{const D=G.rpg.dbg,h=D.hero();D.clearMobs();D.put(300,60);h.hp=100;h.inv=9e9;D.spawnMob({x:h.p.x,z:h.p.z-9,r:'desert',ks:['golem'],n:1,lv:80,tmp:'co',on:true,t:0},0);const m=D.mobs.at(-1);m.mx=m.hp=1e8;m.d={...m.d,hp:1};m.p.set(h.p.x,h.p.y,h.p.z-9);m.al=99;h.dir.set(0,0,-1);D.look(0,.24);window.__m=m})()");G.step(.2,30)
hp0=ev("__m.hp");ev("G.rpg.dbg.hero().en=100;for(const k in G.rpg.dbg.cds)G.rpg.dbg.cds[k]=0;G.rpg.dbg.cast('vthunder')")
T9=0
for t in [.6,.98,1.1,1.2,1.35,1.6,2.0,2.3,3.4]:
    G.step(t-T9,30);T9=t;G.shot('t%.2f'%t)
G.step(4,30);print('dmg',round((hp0-ev("__m.hp"))/1000),ev("G.rpg.dbg.hero().st"),G.err);G.sheet('/home/claude/work/t/eye98.png',3,.8);G.end()
