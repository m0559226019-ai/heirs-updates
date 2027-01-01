from h import *
S=json.loads(PRO);S.update(q=999,act={},lv=60,rk=7,form=4,fl=1,wk=30,ka=0,gl=0,hr=10)
G=Game(640,640,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(-160,34)})()");G.step(1,30)
ev("(()=>{for(const e of document.body.children)if(e.tagName!=='CANVAS')e.style.opacity=0})()")
import cv2
G.g.evaluate("""async()=>{const T=await import('three'),c=await import('./cast.js');await c.need(['zohan','drake','zsalaf','zzalam','zlahab','n_sila','n_layan']);window.MK=(await import('./mobs.js')).makeNpc;const m=new T.Mesh(new T.PlaneGeometry(9,9),new T.ShaderMaterial({fog:false,uniforms:{a:{value:new T.Color('#2a1a4a')},b:{value:new T.Color('#8a5ae0')}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 a,b;varying vec2 u;void main(){float r=length(u*2.2);gl_FragColor=vec4(mix(b,a,smoothstep(0.,1.6,r)),1.);}'}));let s=G.rpg.dbg.hero().m.root;while(s.parent)s=s.parent;s.add(m);window.BG=m}""")
for id,a,b,h in (('zohan','#1a1030','#6a3ad0',1.60),('drake','#2a0a12','#c04050',1.70),('zsalaf','#120c22','#6a4ab0',1.72),('zzalam','#0c0a10','#a02034',1.72),('zlahab','#2a0c08','#e0803a',1.72)):
    ev(f"G.rpg.dbg.pickHero('{id}');G.rpg.dbg.hero().dir.set(0,0,1);G.rpg.dbg.hero().weak=1;BG.material.uniforms.a.value.set('{a}');BG.material.uniforms.b.value.set('{b}')")
    for k in range(5):
        ev("(()=>{const h=G.rpg.dbg.hero(),n=h.m.by.head.matrixWorld.elements,y=n[13]+.04;window.FC=[n[12]+.27,y+.03,n[14]+.86,n[12]-.02,y-.03,n[14],32];BG.position.set(n[12]-.9,y,n[14]-3);BG.lookAt(n[12]+.27,y,n[14]+.86)})()");G.step(.12,30,True)
    f=G.shot(id)
for id,a,b in (('sila','#0e2a26','#4aa08c'),('layan','#3a2410','#e0b060')):
    ev(f"(()=>{{const h=G.rpg.dbg.hero();h.m.root.visible=false;if(window.NP)NP.root.removeFromParent();window.NP=MK('{id}');NP.root.position.copy(h.p);NP.root.position.x+=6;NP.root.rotation.y=0;BG.parent.add(NP.root);BG.material.uniforms.a.value.set('{a}');BG.material.uniforms.b.value.set('{b}')}})()")
    for k in range(5):
        ev("(()=>{const h=NP.A;NP.anim(.6+%d*.02,false,.03);NP.root.updateMatrixWorld(true);const n=h.by.head.matrixWorld.elements,y=n[13]+.04;window.FC=[n[12]+.27,y+.03,n[14]+.86,n[12]-.02,y-.03,n[14],32];BG.position.set(n[12]-.9,y,n[14]-3);BG.lookAt(n[12]+.27,y,n[14]+.86);G.rpg.dbg.hero().m.root.visible=false})()"%k);G.step(.05,30,True)
    G.shot('n_'+id)
print(G.err[:5]);import glob,os
d=max(glob.glob('/home/claude/sh/*'),key=os.path.getmtime);L=[]
for id in ('zohan','drake','zsalaf','zzalam','zlahab','n_sila','n_layan'):
    q=[x for x in glob.glob(d+'/*.png') if x.endswith('_'+id+'.png')][0];im=cv2.imread(q);h=im.shape[0];im=im[int(h*.02):int(h*.98),int(h*.02):int(h*.98)];im=cv2.resize(im,(192,192),interpolation=cv2.INTER_AREA);cv2.imwrite(f'/home/claude/work/v10/pic/{id}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,88]);L.append(im)
cv2.imwrite('/tmp/pk.png',cv2.hconcat(L));G.end()
