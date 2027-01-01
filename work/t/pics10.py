from h import *
import time
S=json.loads(PRO);S.update(q=100,act={},lv=24,rk=1,form=0,fl=1,lk=['wamid','karm'],wb=['kirin','fenix'],ka=1,eq=['wamid','karm',None],egg={'n':7})
G=Game(1000,640,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(2,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl *,#hud *,#ctl,#hud,#wh,#qs,#gain,#mini{opacity:0!important}html.scn::before,html.scn::after{display:none!important}';document.head.append(s)})()")
OUT='/home/claude/work/pic9'
def cam(n,js=None):
    G.shot(n,js=("(()=>{const c=G.cam,D=G.rpg.dbg,h=D.hero();%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"%js) if js else None)
    im=cv2.imread(G.names[-1]);cv2.imwrite(f'{OUT}/{n}.webp',cv2.resize(im,(480,307),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
G.g.evaluate("async()=>{const D=G.rpg.dbg,{need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');for(const q of D.camps)q.t=1e15;D.clearMobs();const q=D.camps.find(q=>q.beast==='shardk'),c=D.camps.find(q=>!q.beast&&q.ks.includes('hound'))||D.camps.find(q=>!q.beast);window.cQ=c;await need(q.ks.map(k=>mobModel(k,'shardk')).concat(['fenix'],c.ks.map(k=>mobModel(k))));D.put(0,150);D.look(2.6,.12);for(let i=0;i<90;i++)G.once(1/30,false);await new Promise(r=>setTimeout(r,1500))}")
near="const y=h.p.y,a=Math.atan2(h.dir.x,h.dir.z)+(%s);c.position.set(h.p.x+Math.sin(a)*%s,y+%s,h.p.z+Math.cos(a)*%s);c.lookAt(h.p.x+Math.sin(a+1.57)*(%s),y+%s,h.p.z+Math.cos(a+1.57)*(%s));c.fov=40"
G.step(2,20);cam('x_egg',near%(3.7,2.3,2.25,2.3,-.35,1.62,-.35))
G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero();const cp={x:h.p.x+3,z:h.p.z+3,r:'valley',ks:cQ.ks,n:3,lv:5,on:true,t:0,tmp:'co'};for(let i=0;i<3;i++){D.spawnMob(cp,i);const m=D.mobs.at(-1);m.st='stun';m.t=-60;m.p.set(h.p.x+h.dir.x*(3+i*.7)+(i-1)*1.9*h.dir.z,h.p.y,h.p.z+h.dir.z*(3+i*.7)-(i-1)*1.9*h.dir.x);m.dir.set(-h.dir.x,0,-h.dir.z)}h.en=100;G.act('hit')}")
G.step(.2,30);cam('x_hunt',near%(2.3,7.5,2.6,7.5,-1.2,1.1,-1.2));ev(D+'clearMobs()')
ev(D+"save().egg={n:10,h:1}")
for i in range(40):
    G.step(.2,20);time.sleep(.1)
    if ev("!!G.rpg.dbg.spoils().kid"): break
G.step(4,30);cam('x_wamid',"const k=D.spoils().kid,p=k.p,a=k.yw+.6;c.position.set(p.x+Math.sin(a)*2.9,p.y+.3,p.z+Math.cos(a)*2.9);c.lookAt(p.x,p.y-.05,p.z);c.fov=40")
sp="()=>{const D=G.rpg.dbg,h=D.hero();D.clearMobs();const q=D.camps.find(q=>q.beast==='shardk');D.spawnMob({...q,x:h.p.x+h.dir.x*11,z:h.p.z+h.dir.z*11,on:true,t:0,hk:null,wb:0},0);const m=D.mobs.at(-1);m.st='stun';m.t=-60;m.hp=m.mx=1e7;h.en=100;h.st='idle';for(const k in D.cds)D.cds[k]=0;D.cast('%s')}"
G.g.evaluate(sp%'wamid');G.step(1.05,30);cam('x_storm1');G.step(.62,30);cam('x_storm2');G.step(2.5,30)
G.g.evaluate(sp%'karm');G.step(.60,30);cam('x_karm',near%(1.9,13,4.5,13,-5,4.2,-5));G.step(.10,30);cam('x_karm2',near%(1.9,13,4.5,13,-5,3.2,-5))
print(G.err);G.sheet('/home/claude/work/t/pics10.png',cols=4,k=.42);G.end()
