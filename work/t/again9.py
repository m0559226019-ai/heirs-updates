from h import *
import json
s=json.loads(PRO); s.update(q=60,act={'m':{'s':1,'c':0}},lv=27,rk=4,form=2,done=['kite'],eq=['horn',None,None],lk=['horn']); s.pop('r9'); G=Game(780,360,lvl=0,save=json.dumps(s)); ev=G.ev
ev("void G.enter()"); n=0
for i in range(400):
    m=ev("[G.mode(),document.getElementById('re9').hidden,G.rpg.save().q,document.getElementById('load').hidden,document.getElementById('film').hidden]")
    if m[0]=='cut': G.step(.3,fps=10); ev("filmSkip()"); n+=1; G.step(.2,fps=10)
    elif not m[1]: G.shot('re9'); ev("document.getElementById('re1').click()"); print('again',i)
    elif m[2]==0 and m[4] and n>=3: break
    G.step(.1,fps=10); G.g.wait_for_timeout(120)
G.step(2); G.g.wait_for_timeout(500); G.step(1); G.shot('w'); print(n,m,ev("(()=>{const s=G.rpg.save();return [s.q,s.qm,s.lv,s.form,s.eq,s.done,s.act,s.r9,G.rpg.heroNow()]})()"),ev("G.rpg.dbg.nearL()")); ev("document.getElementById('mnB').click()"); G.g.wait_for_timeout(600); ev("document.querySelector('.nd[data-k=hero]').click()"); G.g.wait_for_timeout(500); G.shot('heroes'); G.sheet(cols=2,k=.9); print(G.err[:3]); G.end()
