from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1)
G=Game(300,150,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);G.world();G.step(1,30)
for a in [['shard',1,5.5,110,1,0],['shard',1,5.5,110,0,0],['shard',1,5.5,240,1,0],['hound',3,5.5,110,1,1],['rust',2,5.5,110,1,1],['golem',1,5.5,110,1,0],['ape',1,5.5,110,1,0],['moth',2,5.5,110,1,0],['crab',1,7,110,1,0]]:
    print(a,G.g.evaluate(open('combo.js').read(),a),flush=True)
print(G.err[:3]);G.end()
