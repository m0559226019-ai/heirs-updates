"""python3 port.py OUT hour 'yaw,pitch,dist,h,fov' ... : portraits of the hero in the game"""
import os,sys,json; os.environ['GDIR']=os.environ.get('GD','/home/claude/work/v10'); os.environ['FCAM']='1'
from h import *
from fgt import S0
S=S0(62);S['eat']=5;S['hr']=float(sys.argv[2]);S.update(json.loads(os.environ.get('SV','{}')));G=Game(620,760,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.ev('G.lowres=0')
G.ev("""(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(%s);})()"""%os.environ.get('AT','150,-96'))
G.ev("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(style){visibility:hidden!important}canvas#c{visibility:visible!important}';document.head.append(s)})()")
if os.environ.get('JS'): G.ev(os.environ['JS'])
G.step(1.2)
for a in sys.argv[3:]:
    y,p,d,h,f=map(float,a.split(','))
    G.ev(f"(()=>{{const H=G.rpg.dbg.hero(),m=H.p,q=H.m.root.rotation.y+{y},g=G.rpg.dbg.LY;let ex=m.x+Math.sin(q)*{d}*Math.cos({p}),ez=m.z+Math.cos(q)*{d}*Math.cos({p}),ey=m.y+{h}+Math.sin({p})*{d};const gy=g(ex,ez)+.25;if(ey<gy)ey=gy;window.FC=[ex,ey,ez,m.x,m.y+{h},m.z,{f}];}})()"); G.step(.15); G.shot('p'+a)
print(G.err[:3]);G.sheet(sys.argv[1],4)
