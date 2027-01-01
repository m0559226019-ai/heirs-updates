# one view of every town: regs.py HOUR out [names] [dist] [height]
from h import *
import json,sys,math
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=float(sys.argv[1]))
P=dict(nag3=(0,40,34),caravan=(430,150,30),port=(110,460,28),camp=(-340,170,26),tower=(-490,50,40),abbey=(-130,-420,30),lastfire=(300,-310,22),heart=(450,-450,46),crater=(545,10,26),light=(235,545,16),oldtree=(90,-90,18),peak=(20,-570,20))
names=sys.argv[3].split(',') if len(sys.argv)>3 else list(P)
dk=float(sys.argv[4]) if len(sys.argv)>4 else 1.7; hk=float(sys.argv[5]) if len(sys.argv)>5 else 14
G=Game(800,450,lvl=1,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(3,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s)})()")
for k in names:
    x,z,r=P[k]; cx,cz=x+r*dk*.45,z+r*dk
    gy=ev(f"(()=>{{const D=G.rpg.dbg,h=D.hero();G.rpg.save().hr={sys.argv[1]};for(const c of D.camps)c.t=1e15;D.clearMobs();h.p.x={x};h.p.z={z}+{r*.5};h.p.y=D.LY({x},{z}+{r*.5});h.v.set(0,0,0);return D.LY({x},{z});}})()")
    G.step(1.2,30)
    ev(f"window.FC={json.dumps([cx,gy+hk,cz,x,gy+4,z,55])}");G.shot(k);ev("window.FC=null")
G.sheet(sys.argv[2],cols=2,k=.8);print(G.err[:4]);G.end()
