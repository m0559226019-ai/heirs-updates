# pictures of the hero's forms for the book: g9/pic/f1..4 (this world) and g1..4 (the galaxy)
from h import *
import sys
G=Game(760,760,lvl=0,save=PRO);ev=G.ev;ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})")
G.g.evaluate('''(async()=>{const T=await import('three');const {GX}=await import('./gfx.js');window.SP=await import('./spoils.js');window.studio=()=>{GX.sun.value.set(.55,.55,.75).normalize();GX.sunC.value.set('#fff1de').multiplyScalar(1.0);GX.skyA.value.set('#9db4ea').multiplyScalar(.55);GX.gndA.value.set('#7a6a86').multiplyScalar(.45);GX.fogR.value.set(400,.0001,1.3,0);G.arena().G.visible=false;G.GU.rayK&&(G.GU.rayK.value=0)};
window.paint=c=>{const cv=document.createElement('canvas');cv.width=256;cv.height=256;const x=cv.getContext('2d'),g=x.createRadialGradient(128,110,6,128,128,180);g.addColorStop(0,c);g.addColorStop(.5,'#1a1c44');g.addColorStop(1,'#070818');x.fillStyle='#070818';x.fillRect(0,0,256,256);x.globalAlpha=.55;x.fillStyle=g;x.fillRect(0,0,256,256);x.globalAlpha=1;for(let i=0;i<70;i++){x.fillStyle='rgba(255,255,255,'+Math.random()*.7+')';x.fillRect(Math.random()*256,Math.random()*256,1,1)}const t=new T.CanvasTexture(cv);t.colorSpace=T.SRGBColorSpace;if(!window.bk){window.bk=new T.Mesh(new T.PlaneGeometry(14,14),new T.MeshBasicMaterial({fog:false}));G.scene.add(bk)}bk.material.map=t;bk.material.needsUpdate=true};window.rdy=1})()''')
G.g.wait_for_function('window.rdy')
for w in 'fg':
    ev("SP.setWorld(%s)"%('true' if w=='g' else 'false'))
    ev("window.kk=0;G.hero('shihab').then(()=>{window.kk=1})");G.g.wait_for_function('window.kk');y=ev("G.P().p.y")
    for f in (1,2,3,4):
        c=ev("G.CH.shihab.forms[%d].c"%f);ev("paint('%s')"%c)
        ev("(()=>{const P=G.P();P.form=%d;P.m.setForm(%d);P.st='idle';P.t=0;P.clip='rest';G.eye=[.62,%f,4.5,0,%f,0,31]})()"%(f,f,y+1.05,y+1.12))
        ev("(()=>{bk.position.set(-.7,1.1,-4.2);bk.lookAt(.75,1.1,4.5);studio()})()")
        for i in range(8): G.step(.25); ev("studio()")
        ev("(()=>{const A=G.P().m;A.bt=9;for(let i=0;i<20;i++)A.look(.05)})();studio();G.once(.0001,true)");p=f'/tmp/{w}{f}.png';G.g.screenshot(path=p);G.names.append(p)
        im=cv2.imread(p)[:,80:680];cv2.imwrite(p,im);cv2.imwrite(f'/home/claude/work/v10/pic/{w}{f}.webp',cv2.resize(im,(300,380),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,86])
G.sheet('/tmp/fp.png',cols=4,k=.55);print(G.err);G.end()
