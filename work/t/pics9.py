from h import *
import time
S=json.loads(PRO);S.update(q=100,act={},lv=78,rk=6,form=0,fl=1,lk=['karm','wamid','horn'],wb=['kirin','fenix'],ka=1,eq=['karm','horn','wamid'],egg={'n':6})
G=Game(1000,640,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20)
hide="for(const k of ['ctl','hud','wh','banner','toast','gain','film','msg','qc','say','sub','low','sting','combo','boss','bh','bb','big','bs','bossN','lead'])if(document.getElementById(k))document.getElementById(k).style.visibility='hidden'"
ev(hide);ev("[...document.body.children].forEach(e=>{if(e.tagName!=='CANVAS'&&!e.querySelector('canvas'))e.style.visibility='hidden'})");ev(D+"save().hr=10;"+D+"camps.forEach(q=>q.t=1e15);"+D+"clearMobs()")
OUT='/home/claude/work/pic9';os.makedirs(OUT,exist_ok=True)
def cam(n,js,keep=True):
    G.shot(n,js="(()=>{const c=G.cam,D=G.rpg.dbg,h=D.hero();%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"%js)
    im=cv2.imread(G.names[-1]);cv2.imwrite(f'{OUT}/{n}.webp',cv2.resize(im,(480,307),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
FR="const m=D.mobs.find(m=>m.big),r=m.m.root;h.m.root.visible=false;m.bg.visible=m.fg.visible=false;r.updateMatrixWorld(true);const b=new (c.position.constructor)(),mn=b.clone().setScalar(1e9),mx=b.clone().setScalar(-1e9);for(const k in m.m.A.by){m.m.A.by[k].getWorldPosition(b);mn.min(b);mx.max(b)}const C=mn.clone().add(mx).multiplyScalar(.5),R=mx.distanceTo(mn)*.5+1,a=Math.atan2(m.dir.x,m.dir.z)+(%s);c.position.set(C.x+Math.sin(a)*R*%s,C.y+R*%s,C.z+Math.cos(a)*R*%s);c.lookAt(C.x,C.y,C.z);c.fov=46"
for k,an,dd,up in (('ramk',.6,2.3,.15),('hawkk',.45,2.2,-.05),('shardk',.4,2.4,.1),('kirin',.75,2.1,.12),('fenix',.45,2.2,-.12)):
    G.g.evaluate("async n=>{const D=G.rpg.dbg,{need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');const q=D.camps.find(q=>q.beast===n&&q.wb);await need(q.ks.map(k=>mobModel(k,n)));D.put(q.x+17,q.z);D.clearMobs();for(let i=0;i<8;i++)G.once(.05,false);D.clearMobs();D.spawnMob({...q,on:true,t:0,hk:null},0);const m=D.mobs.at(-1);m.st='idle';m.t=0;m.cd=99;m.seen=1;m.dir.set(.8,0,.6).normalize()}",k)
    ev(D+"hero().inv=1e9");G.step(.6,20);ev(hide);cam('x_'+k,FR%(an,dd,up,dd));ev(f"{D}hero().m.root.visible=true;{D}clearMobs()")
ev(f"{D}put(-20,120)")
def calm():
    for i in range(80):
        G.step(.5,20);time.sleep(.05)
        if ev("!G.stage.on&&G.mode()==='world'&&G.rpg.dbg.hero().st==='idle'"): break
    ev("G.rpg.dbg.hero().form=0;G.rpg.dbg.hero().m.setForm(0)");G.step(3,20)
calm();ev(f"{D}look(2.6,.12)");G.step(2,20)
near="const y=h.p.y,a=Math.atan2(h.dir.x,h.dir.z)+(%s);c.position.set(h.p.x+Math.sin(a)*%s,y+%s,h.p.z+Math.cos(a)*%s);c.lookAt(h.p.x+Math.sin(a+1.57)*(%s),y+%s,h.p.z+Math.cos(a+1.57)*(%s));c.fov=40"
cam('x_egg',near%(3.6,3.1,2.2,3.1,-.25,1.55,-.25));cam('x_egg2',near%(.5,3.0,1.8,3.0,.3,1.5,.3))
ev(D+"save().egg={n:10,h:1}")
for i in range(40):
    G.step(.2,20);time.sleep(.1)
    if ev("!!G.rpg.dbg.spoils().kid"): break
G.step(4,30);n0=len(G.names)
kc="const k=D.spoils().kid,p=k.p,a=k.yw+(%s);c.position.set(p.x+Math.sin(a)*%s,p.y+%s,p.z+Math.cos(a)*%s);c.lookAt(p.x,p.y-.05,p.z);c.fov=40"
cam('x_wamid',kc%(.6,3.0,.35,3.0));cam('x_wamid2',near%(.3,5.0,2.2,5.0,0,2.1,0))
for i in range(10):
    ev("G.mv.y=-1;G.rpg.dbg.look(2.6,.2)");G.step(.1,30);cam('m%d'%i,kc%(.9,3.2,.5,3.2))
ev("G.mv.y=0");G.step(1,20)
G.g.evaluate("async()=>{const D=G.rpg.dbg;D.cds.karm=0;D.hero().en=100;D.look(2.6,.2);D.cast('karm')}")
G.step(.55,30);cam('x_karm',near%(2.4,9.5,4.5,9.5,0,4.6,0));G.step(.06,30);cam('x_karm2',near%(2.4,9.5,4.5,9.5,0,3.6,0))
print(G.err,len(G.names));G.sheet('/home/claude/work/t/pics9.png',cols=5,k=.38);G.end()
