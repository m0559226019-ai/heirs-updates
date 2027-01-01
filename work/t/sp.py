# what the legends leave: pictures of the arm, the daughter, the shard, the arts
from h import *
import sys,json,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,wb=['kirin','fenix','draco','malik'],egg={'n':10,'h':1},gf=[1,2,3,4],gv=1,rl='karm',gt={})
G=Game(1100,620,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30);print(G.err)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
wait=lambda n:[(time.sleep(.5),G.step(.1,20)) for i in range(n)]
near="(()=>{const c=G.cam,h=G.rpg.dbg.hero(),D=h.dir,p=h.p;c.position.set(p.x+D.x*%s-D.z*%s,p.y+%s,p.z+D.z*%s+D.x*%s);c.lookAt(p.x,p.y+%s,p.z);c.fov=%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"
N=lambda f=2.4,s=.9,u=1.5,l=1.1,v=44:near%(f,s,u,f,s,l,v)
ev(f"{D}put(-150,60)");wait(8);ev(hide);ev(f"{D}hero().inv=9e9");G.step(1.5,24)
G.g.evaluate("""async()=>{const {need}=await import('./cast.js');await need(['golem','hound','ram','fenix'])}""")
W=sys.argv[1:] or ['arm','kid','karm','wamid','dbreath','tame','form','forms']
if 'arm' in W: G.shot('arm',js=N(1.7,-1.0,1.3,1.05,42))
if 'kid' in W: G.shot('kid',js=N(4.6,1.6,2.2,2.2,52))
def mobs(k,n=4,z=9): ev(D+'clearMobs()');ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero(),cp={{x:h.p.x,z:h.p.z-{z},r:'valley',ks:['{k}'],n:{n},lv:40,tmp:'t',on:true,t:0}};for(let i=0;i<{n};i++){{D.spawnMob(cp,i);const m=D.mobs.at(-1);m.p.set(h.p.x+(i-1.5)*3,0,h.p.z-{z}-i%2*2);m.al=9}}h.dir.set(0,0,-1)}})()")
for a,k,ts in (('karm','golem',(.45,.45)),('wamid','hound',(.5,.35)),('dbreath','ram',(.7,.5))):
    if a in W:
        ev(D+'clearMobs()');G.step(1.4,20);mobs(k);G.step(.1,20);ev(f"{D}hero().en=100;{D}cast('{a}')");
        for i,t in enumerate(ts): G.step(t,30);ev(hide);G.shot(a+str(i))
if 'tame' in W:
    ev(D+'clearMobs()');G.step(1.4,20);mobs('hound',5,6);G.step(.1,20);ev(f"{D}mobs.forEach((m,i)=>{{m.lv=i<3?20:80}})");ev(f"{D}hero().en=100;{D}cast('azure')");G.step(1.0,30);ev(hide);G.shot('az');G.step(1.6,30);ev(hide);G.shot('tame');print(ev(f"{D}mobs.map(m=>[m.k,m.lv,(m.tm||0).toFixed(1),m.st,m.hp|0,m.mx|0])"));G.step(3,20);print(ev(f"{D}mobs.map(m=>[m.k,m.lv,(m.tm||0).toFixed(1),m.st,m.hp|0,m.mx|0])"))
if 'form' in W or 'forms' in W:
    ev(D+'clearMobs()');ev(f'{D}put(36,74)');G.step(1.5,20);G.g.evaluate("()=>{G.rpg.dbg.toGalaxy()}")
    for i in range(80):
        G.step(.2,6)
        if ev(f"!!({D}rmNow()&&{D}rmNow().gal)"): break
        time.sleep(.5)
    wait(6);ev(hide);ev(f"{D}hero().inv=9e9")
    for i in ([1,2,3,4] if 'forms' in W else [4]):
        ev(f"(()=>{{const h={D}hero();h.form={i};h.m.setForm({i});h.core=100;h.dir.set(.3,0,1).normalize()}})()");G.step(1.6,24);ev(hide);G.shot(f'f{i}',js=N(3.4,.9,1.2,1.25,48))
    ev(f"{D}hero().p.y+=0");G.shot('f4b',js=N(1.5,.5,1.7,1.55,40))
G.sheet(k=.9);print(G.err);G.end()
