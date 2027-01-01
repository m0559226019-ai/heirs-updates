from h import *
import time,sys
S=json.loads(PRO);S.update(q=100,act={},lv=24,rk=1,form=0,fl=1,lk=['wamid'],wb=[],ka=1,eq=['wamid',None,None])
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(3,30)
G.g.evaluate("async()=>{const D=G.rpg.dbg,{need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');for(const q of D.camps)q.t=1e15;D.clearMobs();const q=D.camps.find(q=>q.beast==='shardk');await need(q.ks.map(k=>mobModel(k,'shardk')).concat(['fenix']));G.relics;D.put(-20,120);for(let i=0;i<70;i++)G.once(1/30,false);await new Promise(r=>setTimeout(r,1500));const h=D.hero();D.spawnMob({...q,x:h.p.x+9,z:h.p.z+4,on:true,t:0,hk:null,wb:0},0);const m=D.mobs.at(-1);m.st='stun';m.t=-60;m.hp=m.mx=1e7;h.dir.set(.9,0,.4).normalize();D.look(Math.atan2(-.9,-.4),.2);for(let i=0;i<5;i++)G.once(1/30,false);h.en=100;h.hp=100;window.h0=m.hp;D.cast('wamid')}")
print(ev("[G.rpg.dbg.hero().st,G.rpg.dbg.hero().sk]"))
T=[.18,.4,.7,1.0,1.35,1.5,1.56,1.66,1.85,2.1,2.4,2.8];t=0
for i,x in enumerate(T):
    G.step(x-t,30);t=x;G.shot('s%d'%i)
G.step(1.2,30);print(ev("[G.rpg.dbg.hero().st,window.h0-G.rpg.dbg.mobs[0].hp,G.rpg.dbg.hero().hp]"),G.err[:4]);G.sheet('/home/claude/work/t/scene.png',cols=4,k=.55);G.end()
