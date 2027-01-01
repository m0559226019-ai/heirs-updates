# close pictures from any side: e8.py name...
from h import *
import sys
G=Game(1280,600,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');ev('G.setLvl(1)');G.world();G.step(.8,30)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
print(ev("Object.keys(G.rpg.dbg).join()"))
def close(n,x,z,h,off,to,f=34):
    ev(f"({D}save().hr={h},{D}put({x},{z}),{D}look(0,.05))");G.step(1.2,20);ev(hide)
    G.shot(n,js=f"""(()=>{{const c=G.cam,p=G.rpg.dbg.hero().p;c.position.set(p.x+({off[0]}),p.y+({off[1]}),p.z+({off[2]}));c.lookAt(p.x+({to[0]}),p.y+({to[1]}),p.z+({to[2]}));c.fov={f};c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()}})()""")
for a in (0,2.1,4.2):
    import math
    close('h%d'%a,-3,30,10,(math.sin(a)*2.2,1.7,math.cos(a)*2.2),(0,1.45,0))
G.sheet(k=.75);print(G.err);G.end()
