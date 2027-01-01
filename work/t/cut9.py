# cut-outs of the heroes for the cover: python cut9.py id:pose:yaw:eyeh ... -> /tmp/cut/ID.png (RGBA)
from h import *
import numpy as np,sys,os
os.makedirs('/tmp/cut',exist_ok=True); W,H=(int(os.environ.get('CW','1100')),int(os.environ.get('CH','1000')))
G=Game(W,H,lvl=0,save=PRO);ev=G.ev;ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})")
G.g.evaluate('''(async()=>{const T=await import('three');const {GX}=await import('./gfx.js');window.T3=T;window.studio=()=>{GX.sun.value.set(-.55,.62,.62).normalize();GX.sunC.value.set('#ffe2c0').multiplyScalar(1.15);GX.skyA.value.set('#8f8ae8').multiplyScalar(.62);GX.gndA.value.set('#8a7aa8').multiplyScalar(.55);GX.fogR.value.set(400,.0001,1.3,0);GX.cl.value.set(0,0,.0052,0);G.arena().G.visible=false;G.GU.rayK&&(G.GU.rayK.value=0)};const m=new T.Mesh(new T.PlaneGeometry(90,90),new T.MeshBasicMaterial({color:'#000',fog:false,toneMapped:false}));window.bk=m;G.scene.add(m);})()''')
G.g.wait_for_function('window.bk')
for a in sys.argv[1:]:
    n,ps,yw,eh,fv,ty=(a.split(':')+['','','','',''])[:6]; ty=float(ty or .95); yw=float(yw or 0); eh=float(eh or .9); fv=float(fv or 30)
    ev("""(async()=>{window.kk=0;const c=await import('./cast.js');await c.need(['%s']);if(window.nn){G.scene.remove(window.nn.root);window.nn.dispose()}const A=window.nn=new c.Actor('%s');A.play('rest',1);G.scene.add(A.root);const P=G.P();P.m.root.visible=false;P.p.x=300;A.root.rotation.y=%f;A.play('%s',1);for(let i=0;i<60;i++){A.pose(.6+i*.016,.016,0);A.root.position.set(0,0,0);A.root.updateMatrixWorld(true);A.wind.set(-1.2,.5,-.4);A.cloth(.016);A.look(.016)}const s=A.settle();A.root.position.y=-s;A.root.updateMatrixWorld(true);window.kk=1})()"""%(n,n,yw,ps)); G.g.wait_for_function('window.kk')
    ev("G.eye=[0,%f,4.4,0,%f,0,%f]"%(eh,ty,fv)); im=[]
    for col in ('#000','#fff'):
        ev("(()=>{bk.material.color.set('%s');bk.position.set(0,0,-6);G.P().m.root.visible=false;studio();G.once(.0001,true);G.once(.0001,true)})()"%col); p='/tmp/cut/t.png'; G.g.screenshot(path=p); im.append(cv2.imread(p).astype(np.float32))
    k,w=im; al=1-np.clip((w-k).mean(2)/max(1,np.percentile(w-k,99)),0,1); al=np.clip((al-.04)/.92,0,1); rgb=np.where(al[...,None]>.01,k/np.maximum(al[...,None],.01),0).clip(0,255); cv2.imwrite(f'/tmp/cut/{n}_{ps}.png',np.dstack([rgb,al*255]).astype(np.uint8)); print(n,al.mean().round(3))
G.end()
names=['_'.join(a.split(':')[:2]) for a in sys.argv[1:]]; ims=[]
for n in names: q=cv2.imread(f'/tmp/cut/{n}.png',-1).astype(np.float32); a=q[...,3:]/255; ims.append(cv2.resize((q[...,:3]*a+np.array([120,60,60])*(1-a)).astype(np.uint8),(550,500)))
cv2.imwrite('/home/claude/c1.png',cv2.vconcat([cv2.hconcat((ims+[ims[0]*0]*3)[i:i+3]) for i in range(0,len(ims),3)]))
