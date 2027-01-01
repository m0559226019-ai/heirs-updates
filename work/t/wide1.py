import os; os.environ['GDIR']='/home/claude/work/v10'; os.environ['FCAM']='1'
from h import *
import sys
from fgt import S0
S=S0(62);S.update(hr=10.0,pos=[10,130],wd=1)
P=json.loads(sys.argv[2])
G=Game(1280,620,lvl=int(os.environ.get('LV','0')),save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(1,30)
print(G.err[:6],flush=True)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas){visibility:hidden!important}body *:not(canvas):not(style){visibility:hidden!important}canvas#c{visibility:visible!important}';document.head.append(s)})()")
for n,x,z,yaw,up,pt,cd in P:
    ev(f"(()=>{{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put({x},{z})}})()");G.step(1.6,30)
    ev(f"(()=>{{const p=G.rpg.dbg.hero().p,x=p.x-Math.sin({yaw})*{cd},z=p.z-Math.cos({yaw})*{cd},y=Math.max(G.rpg.dbg.LY(x,z),p.y-1)+{up};window.FC=[x,y,z,x+Math.sin({yaw})*20,y+{pt}*20,z+Math.cos({yaw})*20,55];}})()");G.step(.3,30);G.shot(n)
    print(n,ev("JSON.stringify([G.rpg.dbg.hero().p,G.rn.info.render])"),flush=True)
print(G.err[:6]);G.sheet(sys.argv[1],2,.8);G.end()
