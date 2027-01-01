from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,fl=1)
G=Game(400,200,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(.5,20);o=G.g.evaluate(open('shape3.js').read());open('shape2.txt','w').write(o);print(o[:9000]);G.end()
