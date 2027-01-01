from h import *
import json,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1)
G=Game(420,200,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);G.world();G.step(1,30)
print(G.g.evaluate(open('talks3.js').read(),[a,b]));print('ERR',G.err[:5]);G.end()
