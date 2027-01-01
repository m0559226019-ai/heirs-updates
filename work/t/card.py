from h import *
import json,sys,shutil
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
X=sys.argv[1]
G=Game(1500,1080,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s);const D=G.rpg.dbg,h=D.hero();for(const c of D.camps)c.t=1e15;D.clearMobs();h.form=0;h.m.setForm(0)})()");G.step(2,30)
bg={'A':"['#dff6ff','#7fb4ea','#2c3f8f']",'B':"['#d9c6ff','#6a4fc0','#1c1440']"}[X];st={'A':"'#ffffff'",'B':"'#e9dcff'"}[X]
L={'front':"clip:'rest',yaw:.30,d:5.4,y:1.05,ty:.92,x:0",'back':"clip:'rest2',yaw:Math.PI-.35,d:5.4,y:1.1,ty:.92,x:0",'face':"clip:'rest2',yaw:.38,d:2.6,y:1.62,ty:1.56,x:.02,fov:17",'act':"clip:'menu',yaw:.15,d:5.4,y:.8,ty:.92,x:0"}
print(ev("(()=>{const m=G.rpg.dbg.hero().m;return Object.keys(m).slice(0,60).join()})()"))
for n,o in L.items():
    G.g.evaluate("async()=>{window.CD=await import('./card.js');G.once(.016,true);const h=G.rpg.dbg.hero();h.form=0;h.m.setForm(0)}")
    G.shot(n,js="(()=>{const o={bg:%s,star:%s,%s},h=G.rpg.dbg.hero();CD.pose(h,o.clip,80,%s);CD.shootCard(G.rn,h,innerWidth,innerHeight,o)})()"%(bg,st,o,'[.10,.05,-.25]' if n!='back' else '[.2,.1,-.5]'))
    import cv2;im=cv2.imread(G.names[-1]);h_,w_=im.shape[:2];c_=int(h_*2/3);cv2.imwrite(f'/home/claude/work/t/card{X}_{n}.png',im[:,(w_-c_)//2:(w_+c_)//2])
print(G.err[:4]);G.end()
