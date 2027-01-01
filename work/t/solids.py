from h import *
import json,sys
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1)
G=Game(200,100,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
r=G.g.evaluate(open('solids.js').read(),[int(sys.argv[1]),int(sys.argv[2])]);print(r[0],r[1],len(r[2]));print('\n'.join(sorted(r[2])));print('ERR',G.err[:5]);G.end()
