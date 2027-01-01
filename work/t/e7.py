# close looks: hero, people, monsters, a fight
from h import *
import sys
G=Game(1280,600,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');ev('G.setLvl(1)');G.world();G.step(.8,30)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
def cam(px,py,pz,ax,ay,az,f=36): ev(f"(()=>{{const c=G.cam,p=G.rpg.dbg.me? G.rpg.dbg.me().p : null;c.fov={f};c.updateProjectionMatrix();}})()")
def at(x,z,y,p,h,n,extra=None,t=1.2):
    ev(f"({D}save().hr={h},{D}put({x},{z}),{D}look({y},{p}))");G.step(t,20);
    if extra: ev(extra);G.step(1.0,20)
    G.g.wait_for_timeout(250);ev(hide);G.step(.3);G.shot(n)
at(-3,26,3.5,.05,9,'hero');at(-60,-500,2,.05,10,'pine');at(-95,205,2.9,.10,7.2,'lake2');at(-20,-560,1.2,.06,13,'peak')
G.sheet(k=.75);print(G.err);G.end()
