from h import *
import json,sys
W,H=[int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x')]
s=json.loads(PRO); s.update(q=6,act={'m':{'s':0,'c':0}},lv=4,pm=[]); s.pop('r9'); G=Game(W,H,lvl=0,save=json.dumps(s)); ev=G.ev
ev("void G.enter()")
for i in range(200):
    G.g.wait_for_timeout(300); G.step(.1,fps=10)
    if ev("G.mode()==='cut'"): break
G.step(3); G.shot('news'); ev("filmSkip()")
for i in range(60):
    G.step(.2,fps=10); G.g.wait_for_timeout(200)
    if ev("!document.getElementById('re9').hidden"): break
G.shot('re9'); ev("document.getElementById('re2').click()"); G.step(1.5); G.shot('world')
# the chapter's end, the quest card
ev("G.rpg.dbg.chapEnd&&G.rpg.dbg.chapEnd(0,()=>{})"); G.step(.3); G.g.wait_for_timeout(500); G.shot('fin'); ev("document.getElementById('fiG').click()"); G.step(.3)
ev("G.rpg.dbg.qcard&&G.rpg.dbg.qcard(1)"); G.g.wait_for_timeout(700); G.step(.3); G.shot('qc')
G.g.wait_for_timeout(6500); ev("G.rpg.dbg.qcard&&G.rpg.dbg.qcard()"); G.g.wait_for_timeout(700); G.shot('qc2')
ev("G.rpg.pause(()=>document.getElementById('qt').click&&0)"); ev("G.rpg.resume()")
G.sheet(cols=2,k=1 if W<700 else .9); print(G.err[:4]); G.end()
