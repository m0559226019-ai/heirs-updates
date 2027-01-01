from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,nk=1,bs=1)
G=Game(520,400,lvl=1,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);G.world();G.step(6,30)
G.g.evaluate("""async()=>{const D=G.rpg.dbg,h=D.hero(),{need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');for(const c of D.camps)c.t=1e15;D.clearMobs();await need([mobModel('hound')]);D.put(-120,60);for(let i=0;i<60;i++)G.once(1/30,false);const cp={x:h.p.x,z:h.p.z-6,r:'valley',ks:['hound'],n:1,lv:30,tmp:'t',on:true,t:0};D.spawnMob(cp,0);const m=D.mobs.at(-1);m.p.set(h.p.x,h.p.y,h.p.z-3);m.st='chase';m.al=99;window.M=m;D.look(1.2,.12);document.getElementById('hud').style.opacity=0;document.getElementById('ctl').style.opacity=0}""")
n=0
for i in range(110):
    if i%5==0: G.ev("G.act('hit')")
    G.ev("(()=>{M.hp=M.mx;M.st==='wind'&&(M.st='chase');G.rpg.dbg.hero().hp=100;G.once(1/30,false);G.once(1/30,true)})()")
    if i>=62 and i%2==0: G.shot('k%02d'%n);n+=1
print(G.err[:2]);G.sheet('/home/claude/work/t/strip.png',cols=6,k=.5);G.end()
