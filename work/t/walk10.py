# walk from the village over the causeway and up to the palace; try the walls from outside
from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=21)
G=Game(800,400,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(6,30)
r=ev("""(async()=>{const L=await import('./land.js'),C=L.CITY,D=G.rpg.dbg,h=D.hero(),o=[];const A=C.br[0],B=C.br[1];
const go=(name,x,z,y,dx,dz,sec,v=6)=>{h.p.set(x,y??D.LY(x,z),z);let jump=0,stuck=0,py=h.p.y,lo=[];for(let i=0;i<sec*30;i++){const x0=h.p.x,z0=h.p.z;h.p.x+=dx*v/30;h.p.z+=dz*v/30;L.pushOut(h.p,.42);const f=Math.max(L.landY(h.p.x,h.p.z),-.22);if(Math.abs(f-py)>.9){jump=Math.max(jump,Math.abs(f-py));lo.push([+Math.hypot(h.p.x-C.x,h.p.z-C.z).toFixed(1),+(f-py).toFixed(1)])}h.p.y=f;py=f;if((h.p.x-x0)*dx+(h.p.z-z0)*dz<.02)stuck++}o.push([name,'end r',+Math.hypot(h.p.x-C.x,h.p.z-C.z).toFixed(1),'y',+h.p.y.toFixed(1),'jump',+jump.toFixed(1),lo.slice(0,3),'stuck',stuck])};
for(const [n,b] of [['nag',A],['port',B]])for(const t of [0,1.8,-1.8]){const x=C.x+b[0]*98+b[1]*t,z=C.z+b[1]*98-b[0]*t;go(n+t,x,z,null,-b[0],-b[1],16)}
for(let i=0;i<8;i++){const a=i*.785+.3;go('swim'+i,C.x+Math.cos(a)*55,C.z+Math.sin(a)*55,-.2,-Math.cos(a),-Math.sin(a),5)}
const n=[-A[1],A[0]];for(const s of [1,-1])go('under'+s,C.x+A[0]*55+n[0]*14*s,C.z+A[1]*55+n[1]*14*s,-.2,-n[0]*s,-n[1]*s,5);
for(let i=0;i<6;i++){const a=i*1.05+.2;go('ring1_'+i,C.x+Math.cos(a)*38.5,C.z+Math.sin(a)*38.5,11.5,-Math.cos(a),-Math.sin(a),4)}
let tr=0;C.mesh.geometry.attributes.position.count;return JSON.stringify([o,C.mesh.geometry.attributes.position.count/3,C.br])})()""")
o=json.loads(r);[print(q) for q in o[0]];print('tris',o[1],o[2],G.err[:3]);G.end()
