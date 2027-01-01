from h import *
import json
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=0)
G=Game(1280,590,lvl=0,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
for x,z,y,hr in ((-150,60,.4,9.5),(6,60,0,17.2),(-95,190,2.6,8),(430,170,1.2,16.5),(-430,20,2.2,10),(20,-520,.6,11),(330,-190,2,22),(110,480,.3,18.2)):
    ev(f"{D}put({x},{z})");ev(f"{D}save().hr={hr}");ev(f"{D}look({y},.12)");G.step(3.2,16);G.g.wait_for_timeout(300);G.step(1,16);ev(hide);G.shot(f'{x}_{z}')
G.sheet(cols=2,k=.78);print(G.err);G.end()
