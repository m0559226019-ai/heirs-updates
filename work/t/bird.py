from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=78,rk=6,form=0,fl=1,lk=['wamid'],wb=['fenix'],ka=1,egg={'n':10,'h':1})
G=Game(780,360,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);print(G.g.evaluate(open('/home/claude/work/t/bird.js').read()));print(G.err[:3]);G.end()
