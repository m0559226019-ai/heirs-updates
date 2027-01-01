# ordinary talk in the world: python tk9.py q step -> the shots of a conversation, cards, panel
from h import *
import sys,json
q=int(sys.argv[1]); st=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 8
s=json.loads(PRO); s.update(q=q,act={'m':{'s':st,'c':0}},lv=max(1,min(66,int(1+65*(q/183)**.93))),rk=0,form=0,pm=[]); G=Game(900,413,lvl=0,save=json.dumps(s)); ev=G.ev; G.world(); G.step(1.5)
print(ev("""(()=>{const D=G.rpg.dbg,g=D.goal('m');D.hero().p.set(g.x+2.2,g.y+.2,g.z+1.6);return [D.nearL&&D.nearL(),g.x|0,g.z|0]})()"""))
for i in range(6): G.step(.4); G.g.wait_for_timeout(350)
print(ev("G.rpg.dbg.nearL()")); G.shot('w'); ev("G.rpg.dbg.use()"); 
for i in range(n):
    G.step(.5,draw=False); G.g.wait_for_timeout(120); G.step(.05,draw=True); G.shot('t%d'%i)
    if ev("G.mode()")!='talk': break
    ev("(()=>{const p=document.querySelector('#tc .pickl');p?p.click():document.getElementById('talk').click()})()")
G.sheet(cols=3,k=.72); print(G.err[:5]); G.end()
