from h import *
import json,sys
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
G=Game(1200,900,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s);const D=G.rpg.dbg,h=D.hero();for(const c of D.camps)c.t=1e15;D.clearMobs();h.form=0;h.m.setForm(0)})()");G.step(2,30)
print(ev("(()=>{const B=G.rpg.dbg.hero().m.by;const o={};for(const k of ['haL','fiL','fjL','tbL','foL']){o[k]=[B[k].position.toArray().map(v=>+v.toFixed(3)),B[k].parent.name]}return JSON.stringify(o)})()"))
import cv2
ims=[]
C=json.loads(sys.argv[1]) if len(sys.argv)>1 else [None]
for c in C:
  for yaw in (.5,-.9,2.2):
    G.g.evaluate("async()=>{window.CD=await import('./card.js');G.once(.016,true)}")
    G.shot('h',js="""(()=>{const h=G.rpg.dbg.hero(),c=%s;window.TH=c;h.m.setForm(0);CD.pose(h,'shihab_st',60,[0,0,0]);const B=h.m.by;h.m.root.position.set(0,0,0);h.m.root.rotation.set(0,%s,0);h.m.root.updateMatrixWorld(true);const p=B.fiL.getWorldPosition(B.fiL.position.clone());CD.shootCard(G.rn,h,innerWidth,innerHeight,{bg:['#dde','#aab','#667'],yaw:%s,d:1.3+p.z,x:p.x,y:p.y+.02,ty:p.y,tx:p.x,fov:16})})()"""%(json.dumps(c),yaw,yaw))
    im=cv2.imread(G.names[-1]);h_,w_=im.shape[:2];ims.append(cv2.resize(im[:,w_//2-450:w_//2+450],(420,420),interpolation=cv2.INTER_AREA))
cv2.imwrite('z.png',cv2.vconcat([cv2.hconcat(ims[i:i+3]) for i in range(0,len(ims),3)]))
print(G.err[:4]);G.end()
