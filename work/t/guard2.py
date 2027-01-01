from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=4,fl=1)
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
S2=dict(S)
G.end()
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30);G.g.wait_for_timeout(1500);G.step(3,30)
G.g.evaluate("()=>{const D=G.rpg.dbg,s=G.rpg.save();s.q=D.MAIN.findIndex(q=>q.id==='bell2');s.act={m:{s:0,c:0}};s.tr='m';D.clearMobs();const g=D.goal('m');D.put(g.x+11,g.z+11)}")
for i in range(12): G.step(.3,30);G.g.wait_for_timeout(200)
G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.mini);if(m){m.st='stun';m.t=-9;D.look(Math.atan2(h.p.x-m.p.x,h.p.z-m.p.z),.2)}}");G.step(.7,30);G.shot('g1')
G.g.evaluate("()=>{const D=G.rpg.dbg;D.clearMobs();for(const k in D.run)delete D.run[k];G.rpg.save().act.m.c=0;G.rpg.save().q=100;D.put(0,150);for(let i=0;i<60;i++){D.clearMobs();G.once(1/30,false)}D.dive('m',{k:'dive',th:'frost',rooms:'s',seed:3,l:[],c:1})}");G.g.wait_for_timeout(6000);G.step(2,30)
G.g.evaluate("()=>{const D=G.rpg.dbg,o=D.realm.m.rooms[1],h=D.hero();h.p.set(o.x,o.y+.2,o.z+4);h.gr=true}")
for i in range(12): G.step(.3,30);G.g.wait_for_timeout(200)
print(ev("(()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.mini);if(!m)return 'no guard';m.st='stun';m.t=-9;D.look(Math.atan2(h.p.x-m.p.x,h.p.z-m.p.z),.2);return m.nm+' x'+D.mobs.length})()"));G.step(.7,30);G.shot('g2')
for i in range(10):
    ev("(()=>{for(const m of G.rpg.dbg.mobs)if(m.st!=='die'){m.hp=0;m.st='die';m.t=0}})()");G.step(.5,30)
print('gate',ev("G.rpg.dbg.realm.gate"),G.err)
G.sheet('/home/claude/work/new-guardians.png',cols=1,k=.9);G.end()
