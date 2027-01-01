from h import *
import json,sys,time
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1,wk=0)
G=Game(780,360,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
FPS=int(sys.argv[1]) if len(sys.argv)>1 else 30
print(G.g.evaluate(open('fly2.js').read(),FPS));print(G.err[:3]);G.end()
