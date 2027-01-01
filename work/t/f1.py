import sys;sys.path.insert(0,'/home/claude/work/t')
from h import *
import json,time
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1,wk=0)
t=time.time();G=Game(780,360,lvl=0,save=json.dumps(S));G.world();print('world',time.time()-t,G.ev('G.mode()'))
t=time.time();G.step(2,30);print('60 steps',time.time()-t)
print(G.ev("JSON.stringify(Object.keys(G))"));print(G.ev("JSON.stringify(Object.keys(G.rpg))"));print(G.ev("JSON.stringify([G.rpg.dbg.hero().p,G.rpg.dbg.know('fly'),G.rpg.dbg.stam()])"));G.shot('a');print(G.names,G.err);G.end()
