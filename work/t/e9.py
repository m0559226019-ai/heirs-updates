# pictures to show: with hud hidden
from h import *
import sys
G=Game(1600,740,lvl=0,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');ev('G.setLvl(0)');G.world();G.step(.8,30)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
V={'village':(-3,24,3.5,.06,9.5),'oasis':(430,128,3.1,.02,10),'lake':(-60,150,1.4,.05,17.2),'snow':(-20,-560,1.2,.03,13)}
for k,(x,z,y,p,h) in V.items():
    ev(f"({D}save().hr={h},{D}put({x},{z}),{D}look({y},{p}))");G.step(1.4,20);G.g.wait_for_timeout(300);ev(hide);G.step(.3);G.shot(k)
G.sheet(k=.7);print(G.err);G.end()
