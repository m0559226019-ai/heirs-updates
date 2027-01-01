from h import *
import json
S=json.loads(PRO);S.update(q=20,lv=14,rk=2)
G=Game(900,410,lvl=2,save=json.dumps(S));G.step(1,20);G.shot('home');G.sheet();print(G.err);G.end()
