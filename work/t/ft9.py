from h import *
import json,sys
q=int(sys.argv[1]) if len(sys.argv)>1 else 20; lv=int(sys.argv[2]) if len(sys.argv)>2 else 30; fm=int(sys.argv[3]) if len(sys.argv)>3 else 0
s=json.loads(PRO); s.update(q=q,act={'m':{'s':0,'c':0}},lv=lv,rk=4,form=3,eq=['horn','wings','sword'],lk=['horn','wings','sword']); G=Game(780,360,lvl=0,save=json.dumps(s)); ev=G.ev; G.world(); G.step(1)
# walk up to the nearest camp
ev("""(()=>{const D=G.rpg.dbg,h=D.hero();const c=D.camps?D.camps.filter(c=>!c.beast).sort((a,b)=>Math.hypot(a.x-h.p.x,a.z-h.p.z)-Math.hypot(b.x-h.p.x,b.z-h.p.z))[1]:null;if(c){h.p.set(c.x+6,D.LY(c.x+6,c.z)+.2,c.z)}})()""")
for i in range(10): G.step(.3); G.g.wait_for_timeout(300)
print(ev("[G.rpg.dbg.mobs.length,G.rpg.dbg.foes()]"))
if fm: ev("G.act('form')"); G.step(1.6)
for i in range(16):
    if i==9: ev("G.act('s1')")
    elif i==12: ev("G.act('dodge');G.btn.dodge=false")
    else: ev("G.act('hit');G.btn.hit=false")
    G.step(.17,fps=30); G.shot('f%d'%i)
G.sheet(cols=4,k=.6); print(G.err[:3]); G.end()
