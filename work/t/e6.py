# free pictures: name:x,z,yaw,pitch,hour[,fly height]
from h import *
import sys
G=Game(1280,600,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');ev('G.setLvl(1)');G.world();G.step(.8,30)
V={'house':(-3,26,.35,.02,9),'house2':(14,44,-1.5,.0,9),'oasis':(430,136,3.1,.03,10),'gate':(405,145,-1.2,.05,16.5),'port':(110,470,2.4,.03,10),'camp':(-338,176,2.6,.03,15),'abbey':(-130,-424,3.14,.0,11),'fire':(300,-300,0,.03,17.8),'lake':(-60,150,1.4,.08,17.4),'light':(222,522,-.55,-.05,9.5),'heart':(420,-420,-.8,.0,20),'night':(-3,30,.35,.02,22),'forest':(40,-70,2.2,.02,8),'snow':(-60,-500,2,.05,10),'tower':(-470,82,.5,-.12,11),'dune':(500,70,2.4,.03,16.8),'tree':(80,-62,.3,-.1,10),'cliff':(-40,-300,.4,.02,12)}
for k in sys.argv[1:]:
    x,z,y,p,h=V[k][:5];ev(f"({D}save().hr={h},{D}put({x},{z}),{D}look({y},{p}))");G.step(1.2,20);G.g.wait_for_timeout(250);ev("document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'");G.step(.3);G.shot(k)
print('info',ev("(()=>{G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true);const r=[G.rn.info.render.calls,G.rn.info.render.triangles];G.rn.info.autoReset=true;return r})()"))
G.sheet(k=.75);print(G.err);G.end()
