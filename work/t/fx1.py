from h import *
from fgt import S0
S=S0(60);S['wk']=31;G=Game(915,412,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1)
ev("import('./cast.js').then(async m=>{const q=await import('./mobs.js');await m.need(['scorp','golem','hound'].map(k=>q.mobModel(k)));window.OKK=1})");G.g.wait_for_function('window.OKK')
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.put(300,60)})()");G.step(1)
for f in (1,2,3,4):
    ev("(()=>{const D=G.rpg.dbg,h=D.hero();D.clearMobs();const cp={x:h.p.x,z:h.p.z-5,r:'desert',ks:['scorp','hound','hound','scorp','hound'],n:5,lv:62,tmp:'co',on:true,t:0};for(let j=0;j<5;j++){D.spawnMob(cp,j);const m=D.mobs.at(-1);m.p.x=h.p.x-4+j*2;m.p.z=h.p.z-4-(j%2)*1.6;m.al=99;m.cd=50}h.core=100;h.hp=100;D.look(0,.24)})()")
    G.step(.3);ev(f"G.rpg.shift({f})");G.step(1.6);ev("G.rpg.dbg.look(0,.24)")
    p0=ev("G.rpg.powNow()");hp0=ev(D+"mobs.reduce((s,m)=>s+m.hp,0)")
    for i in range(24):
        ev("G.act('hit');G.btn.hit=false");G.step(.1)
        if i==12: G.shot(f'f{f}a')
        if i==19: G.shot(f'f{f}b')
    print(f,ev(D+"hero().form"),'power',p0,'damage in 2.4s',round(hp0-ev(D+"mobs.reduce((s,m)=>s+m.hp,0)")),'burning',ev(D+"mobs.filter(m=>m.bu>0).length"),'core',ev(D+"hero().core|0"))
# hovering out of reach
ev("(()=>{const D=G.rpg.dbg,h=D.hero();D.clearMobs();const cp={x:h.p.x,z:h.p.z-9,r:'desert',ks:['golem'],n:1,lv:60,tmp:'co',on:true,t:0};D.spawnMob(cp,0);D.mobs[0].al=99;h.hp=100})()")
l=[]
for i in range(40): ev("(()=>{const h=G.rpg.dbg.hero(),m=G.rpg.dbg.mobs[0];h.p.y=(m?m.p.y:h.p.y)+8;h.v.set(0,0,0)})()");G.step(.2)
print('hover 8 s: hero hp',ev(D+"hero().hp|0"),ev(D+"mobs.map(m=>m.st+m.atk)"));print(G.err);G.sheet(cols=2,k=.72);G.end()
