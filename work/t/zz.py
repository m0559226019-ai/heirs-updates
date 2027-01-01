from h import *
import json,sys,cv2
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
X=sys.argv[1]
G=Game(1500,1080,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s);const D=G.rpg.dbg,h=D.hero();for(const c of D.camps)c.t=1e15;D.clearMobs();h.form=0;h.m.setForm(0)})()");G.step(2,30)
ims=[]
for n,o in (("a","yaw:.38"),("b","yaw:-.75"),("c","yaw:Math.PI-.5")):
    G.g.evaluate("async()=>{window.CD=await import('./card.js');G.once(.016,true);const h=G.rpg.dbg.hero();h.form=0;h.m.setForm(0)}")
    G.shot(n,js="(()=>{const o={bg:['#fff','#ccc','#888'],clip:'rest2',d:2.6,%s,y:1.42,ty:1.32,x:.02,fov:14},h=G.rpg.dbg.hero();CD.pose(h,o.clip,80,[0,0,0]);CD.shootCard(G.rn,h,innerWidth,innerHeight,o)})()"%o)
    im=cv2.imread(G.names[-1]);h_,w_=im.shape[:2];ims.append(im[:,w_//2-330:w_//2+330])
cv2.imwrite('z.png',cv2.hconcat(ims));print(G.err[:3]);G.end()
