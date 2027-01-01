import os; os.environ['GDIR']='/home/claude/work/v10'; os.environ['FCAM']='1'
from h import *
from fgt import S0
S=S0(20);S.update(hr=10.0,pos=[-420,-300],wd=1,cm=1)
G=Game(900,700,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");ev("(()=>{const s=document.createElement('style');s.textContent='#banner{display:none}';document.head.append(s)})()");G.world();G.step(1,30)
# a climbable foot: gentle ground with a steep face uphill
r=ev("""(()=>{const D=G.rpg.dbg,L=D.LY;for(const q of D.camps)q.t=1e15;D.clearMobs();const g=(x,z)=>[(L(x+1.1,z)-L(x-1.1,z))/2.2,(L(x,z+1.1)-L(x,z-1.1))/2.2];let best=null;for(let i=0;i<60000;i++){const x=-540+Math.sin(i*12.9898)*330,z=-410+Math.sin(i*78.233+1)*330,[a,b]=g(x,z),s=Math.hypot(a,b);if(s>.55)continue;const u=a/(s||1),v=b/(s||1);let ok=1;for(let k=4;k<40;k+=3){const [c,d]=g(x+u*k,z+v*k),t=Math.hypot(c,d);if(t<1.7||t>4)ok=0;}if(ok&&L(x,z)>2){best=[x,z,u,v];break;}}return best})()""")
print(r,G.err[:3]); x,z,u,v=r
ev(f"G.rpg.dbg.put({x},{z})");G.step(.5,30)
ev(f"G.rpg.look?0:0")
out=[]
import math
def cam(d=5.5,side=.35,up=2.6):
    ev(f"(()=>{{const p=G.rpg.dbg.hero().p,a=Math.atan2({u},{v})+Math.PI+{side};window.FC=[p.x+Math.sin(a)*{d},p.y+{up},p.z+Math.cos(a)*{d},p.x,p.y+.95,p.z,42]}})()")
ev(f"window.PUSH=setInterval(()=>{{}},1e9)")
for i in range(8):
    ev(f"(()=>{{const D=G.rpg.dbg;window.YW=D.yawNow()}})()")
    G.g.evaluate("""([u,v])=>{const y=window.YW||0;const mv=G.mv||G.E?.mv||G.rpg.E?.mv;window.MV=!!mv;if(mv){const s=Math.sin(y),c=Math.cos(y);mv.x=c*u-s*v;mv.y=s*u+c*v;}}""",[u,v])
    G.step(.5,30);cam();G.step(.04,30)
    if i in(2,4,5,7): G.shot('c%d'%i)
    if i==4: ev('G.act&&0');ev('(()=>{const k=G.rpg.dbg;})()')
    print(i,ev("JSON.stringify([window.MV,G.rpg.dbg.hero().p.y,G.rpg.dbg.hero().clip,G.rpg.dbg.stam&&G.rpg.dbg.stam()])"))
print(G.err[:4]);G.sheet('/tmp/climb.png',2,.8);G.end()
