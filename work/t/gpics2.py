# pictures of the galaxy for the book: beasts and islands -> g9/pic/x_*.webp
from h import *
import json,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,wb=['kirin','fenix'],gt={},gf=[1,2,3],gv=1,egg={'n':10,'h':1})
G=Game(1000,640,lvl=2,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20)
hide="for(const k of ['ctl','hud','wh','banner','toast','gain','film','msg'])if(document.getElementById(k))document.getElementById(k).style.visibility='hidden'"
ev(hide)
def save(n):
    im=cv2.imread(G.names[-1]);cv2.imwrite(f'/home/claude/g9/pic/{n}.webp',cv2.resize(im,(480,307),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
def camshot(n,js): G.shot(n,js="(()=>{const c=G.cam;%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"%js);save(n)
ev(D+'clearMobs()');ev(f"{D}put(36,74)");G.step(2,20)
camshot('x_gate',"G.rpg.dbg.hero().m.root.visible=false;const g=[38,92];const y=G.rpg.dbg.hero().p.y;c.position.set(g[0]-8,y+3.2,g[1]-11);c.lookAt(g[0],y+4.6,g[1]);c.fov=52")
G.g.evaluate("()=>{G.rpg.dbg.hero().m.root.visible=true;void G.rpg.dbg.toGalaxy()}")
for i in range(80):
    G.step(.2,6)
    if ev(f"!!{D}rmNow()"): break
    time.sleep(.5)
G.step(3,20)
def isle(b): return ev(f"(()=>{{const o={D}galaxy().isles().find(o=>o.id==='{b}');return [o.x,o.z,o.r]}})()")
for b in ():
    o=isle(b);ev(f"{D}put({o[0]},{o[1]+o[2]*.55})");G.step(1.2,20);ev(hide)
    camshot('x_'+b,f"const y=G.rpg.dbg.hero().p.y;c.position.set({o[0]+o[2]*1.7},y+{o[2]*.75},{o[1]+o[2]*2.1});c.lookAt({o[0]},y-2,{o[1]});c.fov=56")
ANG={'draco':(-.6,.3,1.1,2.0),'malik':(-.45,.35,1.2),'haris':(-.6,.35,1.1,2.0)}
for b,k,DD in (('draco','draco',1.5),('malik','malik',2.3),('b4','haris',1.6)):
    o=isle(b);ev(f"{D}clearMobs()");G.step(.3,20);ev(f"{D}put({o[0]},{o[1]+o[2]*.75})");ev(f"{D}hero().inv=9e9")
    Q=f"{D}mobs.find(m=>m.st!=='die'&&Math.hypot(m.p.x-({o[0]}),m.p.z-({o[1]}))<{o[2]})"
    for i in range(70):
        G.step(.2,20);time.sleep(.3)
        if ev(f"!!{Q}"): break
    G.step(1.2,20);ev(hide)
    print(k,ev(f"JSON.stringify({D}mobs.map(m=>[m.k,m.m.model,m.cp.beast,m.st,m.h,m.sc]))"))
    for n,an in enumerate(ANG[k]):
        camshot(f'x_{k}{n}',f"const m={Q},r=m.m.root;G.rpg.dbg.hero().m.root.visible=false;r.updateMatrixWorld(true);const b=new (c.position.constructor)(),mn=b.clone().setScalar(1e9),mx=b.clone().setScalar(-1e9);for(const k in m.m.A.by){{m.m.A.by[k].getWorldPosition(b);mn.min(b);mx.max(b)}}const C=mn.clone().add(mx).multiplyScalar(.5),R=mx.distanceTo(mn)*.5+1,h=Math.atan2(m.dir.x,m.dir.z)+({an});c.position.set(C.x+Math.sin(h)*R*{DD},C.y+R*.25,C.z+Math.cos(h)*R*{DD});c.lookAt(C.x,C.y,C.z);c.fov=50")
G.sheet('/tmp/gp.png',cols=4,k=.4);print(G.err);G.end()
