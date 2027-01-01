from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=62,rk=6,form=0,fl=1,wk=255,lk=['horn','sword','wings'],eq=['sword','horn','wings'])
G=Game(300,150,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);G.world();G.step(1,30)
for a in [[['spid','rust','rust'],0,1],[['shade','shade','spid'],4,1],[['golem','ape','mant'],4,0],[['moth','lamp','hawk'],3,0]]: print(G.g.evaluate(open('sky.js').read(),a),flush=True)
print(G.err[:3]);G.end()
