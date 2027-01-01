# look at one step of the tale: python dq.py q step -> what the game says about it
from h import *
import sys,json
q=int(sys.argv[1]); st=int(sys.argv[2]); s=json.loads(PRO); s.update(q=q,act={'m':{'s':st,'c':0}},lv=max(1,min(66,int(1+65*(q/183)**.93))),rk=0,form=0,pm=[]); G=Game(780,360,lvl=1,save=json.dumps(s)); ev=G.ev; G.world(); G.step(1.5)
info="""(()=>{const D=G.rpg.dbg,g=D.goal('m'),s=D.cur('m'),h=D.hero();return JSON.stringify({q:G.rpg.save().q,act:G.rpg.save().act.m,k:s&&s.k,n:s&&s.n,h:s&&s.h,at:s&&s.at,goal:g&&[g.x|0,g.y|0,g.z|0],near:D.nearL(),busy:G.rpg.busy(),mode:G.mode(),hero:[h.p.x|0,h.p.y|0,h.p.z|0],st:h.st,foes:D.foes(),run:D.run.m?Object.keys(D.run.m).map(k=>k+':'+(typeof D.run.m[k]==='object'?'{}':D.run.m[k])).join():0,open:[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id)})})()"""
print(ev(info)); ev("(()=>{const D=G.rpg.dbg,g=D.goal('m');if(g)D.hero().p.set(g.x+1.6,g.y+.3,g.z+1.2)})()"); 
for i in range(5): G.step(.5); G.g.wait_for_timeout(500)
print(ev(info)); G.shot('a')
