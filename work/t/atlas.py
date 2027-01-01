# draws the whole land from straight above, square by square, for the big map
from h import *
import sys,base64,numpy as np
N=int(sys.argv[1]) if len(sys.argv)>1 else 8; PX=int(sys.argv[2]) if len(sys.argv)>2 else 256; only=sys.argv[3:] 
G=Game(900,500,lvl=0,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
ev("""async()=>{const {GX}=await import('./gfx.js');const T=await import('three');window.AT={GX,T};G.rpg.dbg.hero().m.root.visible=false;}""")
S=1400;sz=S/N;rows=[]
def tile(i,j):
    x=-S/2+(i+.5)*sz;z=-S/2+(j+.5)*sz
    ev(f"({D}save().hr=10.2,{D}put({x},{z}))");G.step(.4,20);G.g.wait_for_timeout(60)
    u=G.g.evaluate("""([x,z,sz,px])=>{const {T,GX}=AT,rn=G.rn;const h=sz/2,c=new T.OrthographicCamera(-h,h,h,-h,1,900);c.position.set(x,420,z);c.up.set(0,0,-1);c.lookAt(x,0,z);c.updateMatrixWorld();const f=GX.fogR.value.clone();GX.fogR.value.set(1e5,0,1.3,0);
      for(const m of G.rpg.dbg.mobs)m.m.root.visible=false;const L=G.rpg.land(),vis=[];L.G.traverse(o=>{if(o.isSprite&&o.visible){vis.push(o);o.visible=false}});
      const rt=new T.WebGLRenderTarget(px*2,px*2,{type:T.HalfFloatType,samples:0});rn.setRenderTarget(rt);rn.setClearColor('#123c66',1);rn.clear();rn.render(G.scene,c);
      const b=new Uint16Array(px*px*16);rn.readRenderTargetPixels(rt,0,0,px*2,px*2,b);rn.setRenderTarget(null);rt.dispose();GX.fogR.value.copy(f);for(const o of vis)o.visible=true;
      const o=new Uint8Array(px*px*12),H=T.DataUtils.fromHalfFloat;for(let i=0,k=0;i<b.length;i+=4){for(let q=0;q<3;q++){let v=Math.max(0,H(b[i+q]));v=v/(1+v*.22);o[k++]=Math.min(255,Math.pow(v,1/2.2)*255)}}
      let s='';for(let i=0;i<o.length;i+=32768)s+=String.fromCharCode.apply(null,o.subarray(i,i+32768));return btoa(s)}""",[x,z,sz,PX])
    a=np.frombuffer(base64.b64decode(u),np.uint8).reshape(PX*2,PX*2,3)[::-1,:,::-1];return cv2.resize(a,(PX,PX),interpolation=cv2.INTER_AREA)
if only: 
    a=[tile(*map(int,o.split(','))) for o in only];cv2.imwrite('c1.png',cv2.hconcat(a))
else:
    for j in range(N): rows.append(cv2.hconcat([tile(i,j) for i in range(N)]));print(j,flush=True)
    cv2.imwrite('atlas_raw.png',cv2.vconcat(rows))
print(G.err);G.end()
