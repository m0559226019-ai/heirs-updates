# how the world looks now, at the best level, through a player's eye: python look1.py out.png
from h import *
import sys
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,fl=1,wk=30,hr=17.4,pos=[6,52])
G=Game(1280,590,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(1,30)
P=[('village',6,60,17.4,2.6),('meadow',-120,20,17.6,.6),('lake',-20,150,17.8,-1.2),('coast',60,430,9,0),('desert',300,60,16.5,1.6),('frost',-40,-420,17.7,2.2),('tower',-420,90,18.2,-1.4),('wood',98,-140,8,.5)]
for n,x,z,h,yaw in P:
    ev(f"(()=>{{const D=G.rpg.dbg;D.put({x},{z});G.rpg.save().hr={h}}})()");G.step(2.4,30);ev(f"G.rpg.dbg.look&&G.rpg.dbg.look({yaw},.16)");G.step(.6,30);G.shot(n)
print(G.err[:4],ev("JSON.stringify(G.rn.info.render)"));G.sheet(sys.argv[1] if len(sys.argv)>1 else '/tmp/look1.png',2,.62);print(G.d);G.end()
