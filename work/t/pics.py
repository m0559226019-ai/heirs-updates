from h import *
import numpy as np
G=Game(640,640,lvl=0,save=PRO);ev=G.ev;ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})")
G.g.evaluate('''(async()=>{const T=await import('three');const {GX}=await import('./gfx.js');window.T3=T;window.studio=()=>{GX.sun.value.set(.55,.55,.75).normalize();GX.sunC.value.set('#fff1de').multiplyScalar(1.12);GX.skyA.value.set('#9db4ea').multiplyScalar(.62);GX.gndA.value.set('#7a6a86').multiplyScalar(.5);GX.fogR.value.set(400,.0001,1.3,0);GX.cl.value.set(0,0,.0052,0);G.arena().G.visible=false;G.GU.rayK&&(G.GU.rayK.value=0)};
const cv=document.createElement('canvas');cv.width=cv.height=256;const x=cv.getContext('2d'),g=x.createRadialGradient(150,96,8,128,128,190);g.addColorStop(0,'#6f86c9');g.addColorStop(.42,'#33427f');g.addColorStop(1,'#0c1130');x.fillStyle=g;x.fillRect(0,0,256,256);const t=new T.CanvasTexture(cv);t.colorSpace=T.SRGBColorSpace;const m=new T.Mesh(new T.PlaneGeometry(9,9),new T.MeshBasicMaterial({map:t,fog:false}));window.bk=m;G.scene.add(m);})()''')
G.g.wait_for_function('window.bk')
ids=['sohail','abur','ghumaisa','shihab','saqr','nowara','sakhr','kusuf','dab3','mirror','rasool','ramad']+['n_'+x for x in 'zahra omran hind borai rayhana misbah sabr manar yam luli aida ghareeb sokoon naseem salem nour vm1 vm2 vw1 vw2'.split()]
import sys
if len(sys.argv)>1: ids=sys.argv[1:]
os.makedirs('/home/claude/g9/pic',exist_ok=True)
for n in ids:
    if n.startswith('n_'):
        ev("""(async()=>{window.kk=0;const c=await import('./cast.js');await c.need(['%s']);if(window.nn){G.scene.remove(window.nn.root);window.nn.dispose()}const A=window.nn=new c.Actor('%s');A.play('rest',1);G.scene.add(A.root);const P=G.P();P.m.root.visible=false;const y=0;P.p.x=300;for(let i=0;i<30;i++){A.pose(.3+i*.016,.016,0);A.root.position.set(0,0,0);A.root.updateMatrixWorld(true);A.cloth(.016);A.mood(.016,0)}A.root.position.y=0;const s=A.settle();A.root.position.y=-s;A.root.updateMatrixWorld(true);A.hard=true;for(let i=0;i<20;i++)A.cloth(.016);window.kk=1})()"""%(n,n))
        G.g.wait_for_function('window.kk')
        hy=ev("window.nn.by.head.matrixWorld.elements[13]");sz=ev("window.nn.root.scale.y")
    else:
        ev("window.kk=0;if(window.nn){G.scene.remove(window.nn.root);window.nn.dispose();window.nn=null}G.hero('%s').then(()=>{G.P().clip='%s';window.kk=1})"%(n,'menu' if n in('nowara','ramad') else 'proud' if 0 else 'rest'));G.g.wait_for_function('window.kk');G.step(1.0)
        hy=ev("G.P().m.by.head.matrixWorld.elements[13]")
    y=hy+.045
    ev("G.eye=[.34,%f,1.05,0,%f,0,20.5]"%(y+.02,y+.006));G.step(.05);
    if n.startswith('n_'): ev("window.nn.root.updateMatrixWorld(true)")
    ev("(()=>{const A=window.nn||G.P().m;A.bt=9;for(let i=0;i<20;i++)A.look(.05)})()")
    ev('bk.position.set(-.9,%f,-3.2);bk.lookAt(.34,%f,1.05);studio();G.once(.0001,true)'%(y,y));p='/tmp/pic.png';G.g.screenshot(path=p);im=cv2.imread(p);cv2.imwrite('/home/claude/big/%s.png'%n,im);cv2.imwrite('/home/claude/g9/pic/%s.webp'%n,cv2.resize(im,(192,192),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,88])
print(G.err);G.end()
