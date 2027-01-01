from h import *
import json,time
S=json.loads(PRO);S.update(q=999,act={},lv=72,rk=6,form=4,fl=1,wb=['kirin','fenix','draco','malik'],gf=[1,2,3,4],lk=['karm','wamid'],eq=['karm','wamid',None],ka=1,up=dict(a=18,h=16,e=12,s=12))
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
ev("G.rpg.save().q=G.rpg.dbg.MAIN.length;void G.rpg.dbg.toGalaxy()")
for i in range(70):
    G.g.wait_for_timeout(500);G.step(.1,20)
    if ev("!!(G.rpg.dbg.rm()&&G.rpg.dbg.rm().on)") and not ev("document.getElementById('load').hidden===false"): break
Q="JSON.stringify((()=>{const h=G.rpg.dbg.hero(),s=G.rpg.save();return [h.maxForm,s.gf,s.gn,s.form,h.d.forms.map(f=>f.n)]})())"
G.g.wait_for_timeout(1500);G.step(2,30);print('enter',ev(Q));
for i in range(12):
    G.step(1,30);G.g.wait_for_timeout(700)
ev("G.rpg.dbg.hero().core=100");G.step(.5,30);print('later',ev(Q));G.shot('gal')
ev("document.getElementById('form')&&0");ev("for(let i=0;i<4;i++)G.act('form')");G.step(6,30);print('form now',ev("G.rpg.dbg.hero().form"),ev(Q),G.err)
G.sheet('/home/claude/work/t/gform.png',1);G.end()
