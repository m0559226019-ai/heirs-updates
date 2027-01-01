import os; os.environ['GDIR']='/home/claude/work/v10'; os.environ['FCAM']='1'
from h import *
import sys
from fgt import S0
S=S0(62);S.update(hr=17.0,pos=[-120,20])
P=json.loads(sys.argv[2]) if len(sys.argv)>2 else [['m1',-120,20,16.6,2.6],['m2',-60,-40,17.7,.6],['m3',60,-20,9,-1.2],['m4',-200,60,17.8,3.6]]
G=Game(1280,620,lvl=int(os.environ.get('LV','0')),save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(1,30);os.environ.get('NOHUD') and ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas){visibility:hidden!important}body *:not(canvas):not(style){visibility:hidden!important}canvas#c{visibility:visible!important}';document.head.append(s)})()")
for n,x,z,h,yaw,*r in P:
    up=r[0] if r else 1.5; pt=r[1] if len(r)>1 else 0.02
    ev(f"(()=>{{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put({x},{z});G.rpg.save().hr={h}}})()");G.step(2.2,30)
    ev(f"(()=>{{const p=G.rpg.dbg.hero().p,d={os.environ.get('CD','6')},x=p.x-Math.sin({yaw})*d,z=p.z-Math.cos({yaw})*d,y=Math.max(G.rpg.dbg.LY(x,z),G.rpg.dbg.LY(p.x,p.z)-1)+{up};window.FC=[x,y,z,x+Math.sin({yaw})*20,y+{pt}*20,z+Math.cos({yaw})*20,50];}})()");G.shot(n)
print(G.err[:4],ev("JSON.stringify(G.rn.info.render)"));G.sheet(sys.argv[1],2,.8);G.end()
