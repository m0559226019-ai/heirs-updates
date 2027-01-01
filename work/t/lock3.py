from h import *
S=json.loads(PRO);S.update(q=26,act={},lv=12,rk=2,form=2,fl=1,wk=30,xp=900,ka=1)
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(300,60)})()");G.step(1,30)
yaw="(()=>{const h=G.rpg.dbg.hero(),c=G.cam.position;return +Math.atan2(c.x-h.p.x,c.z-h.p.z).toFixed(2)})()"
def turn(): 
    a=ev(yaw);ev("G.mv.x=.8;G.mv.y=-.6");G.step(3,30);b=ev(yaw);ev("G.mv.x=0;G.mv.y=0");G.step(1,30);return a,b
print('open  walk',turn());G.g.click('#lkB');print('class',ev("document.getElementById('lkB').className"),ev("localStorage.getItem('wsh_cfg')")[-30:]);print('lock  walk',turn())
ev("(()=>{const D=G.rpg.dbg,h=D.hero();h.p.y+=14;D.wing.start(h,false,'#fff');h.gr=false})()");print('lock  fly',turn());ev("G.rpg.dbg.wing.stop()");G.step(2,30)
ev("(()=>{const D=G.rpg.dbg,h=D.hero();D.spawnMob({x:h.p.x+7,z:h.p.z,r:'desert',ks:['scorp'],n:1,lv:30,tmp:'co',on:true,t:0},0);D.mobs.at(-1).al=99})()") if False else None
a=ev(yaw);G.g.mouse.move(430,150);G.g.mouse.down();G.g.mouse.move(560,150,steps=6);G.g.mouse.up();G.step(.5,30);print('finger',a,ev(yaw))
G.shot('hud');ev("void G.rpg.dbg.openLog('side')");G.step(.3,30);G.g.wait_for_timeout(500);G.shot('side')
print([x for x in ev("[...document.querySelectorAll('#lgL .row')].slice(0,3).map(e=>e.innerText)")]);print(G.err);G.sheet('/home/claude/work/t/lock.png',1);G.end()
