# the hero in the game itself: stands, moves, forms
from h import *
import json,sys
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
G=Game(1200,900,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s);const D=G.rpg.dbg,h=D.hero();for(const c of D.camps)c.t=1e15;D.clearMobs();h.form=0;h.m.setForm(0)})()");G.step(2,30)
bg="['#cfd4ea','#8a90b8','#3a3f66']"
L=[('st',0,"clip:'shihab_st',yaw:.5",0),('rest',0,"clip:'rest',yaw:.2",0),('rest2',0,"clip:'rest2',yaw:-.4",0),('run',0,"clip:'rest',yaw:.7",7),('jab',0,"clip:'shihab_a1',yaw:.8,n:5",0),('kick',0,"clip:'shihab_a3',yaw:.8,n:7",0),('f1',1,"clip:'shihab_st',yaw:.3",0),('f2',2,"clip:'shihab_st',yaw:.3",0),('f3',3,"clip:'shihab_st',yaw:.3",0),('f4',4,"clip:'shihab_st',yaw:.3",0),('back4',4,"clip:'rest',yaw:3.5",0),('fly',0,"clip:'fly',yaw:1.2",0)]
if len(sys.argv)>1: L=[l for l in L if l[0] in sys.argv[1].split(',')]
import cv2
ims=[]
for n,f,o,sp in L:
    G.g.evaluate("async()=>{window.CD=await import('./card.js');G.once(.016,true)}")
    G.shot(n,js="(()=>{const o={bg:%s,y:1.05,ty:.92,d:5.2,%s},h=G.rpg.dbg.hero();h.form=%d;h.m.setForm(%d);CD.pose(h,o.clip,o.n||70,[.06,.02,-.10],%s);CD.shootCard(G.rn,h,innerWidth,innerHeight,o);h.m.setForm(0);h.form=0})()"%(bg,o,f,f,sp))
    im=cv2.imread(G.names[-1]);h_,w_=im.shape[:2];ims.append(cv2.resize(im[:,w_//2-330:w_//2+330],(480,654),interpolation=cv2.INTER_AREA))
while len(ims)%4: ims.append(ims[0]*0)
cv2.imwrite('z.png',cv2.vconcat([cv2.hconcat(ims[i:i+4]) for i in range(0,len(ims),4)]))
print(G.err[:4]);G.end()
