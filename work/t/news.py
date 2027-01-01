# the film of the update: two pictures from every shot. args: shot numbers to look at (all if none)
from h import *
import sys,json,time
S=json.loads(PRO) if 'PRO' in globals() else {}
W=[int(x) for x in sys.argv[1:]]
S.update(q=300,act={},lv=62,rk=7,form=4)
G=Game(960,440,lvl=1,save=json.dumps(S),news=True);ev=G.ev;t0=time.time()
ev("void G.enter()");G.g.wait_for_function("G.mode()==='cut'",timeout=400000);print('open',round(time.time()-t0,1))
print('len',ev("G.cut().len"),ev("G.cut().n"),ev("document.getElementById('skip').hidden"))
last=-1;f=0;T=0
while ev("G.mode()")=='cut':
    i=ev("G.cut().i")
    if W and i not in W and i<max(W): ev("(()=>{const a=G.cut().i;for(let k=0;k<400&&G.mode()==='cut'&&G.cut().i===a;k++)G.once(1/15,false)})()");continue
    if W and i>max(W): break
    if i!=last: last=i;f=0
    n=ev("(()=>{const a=G.cut().i;let k=0;for(;k<24&&G.mode()==='cut'&&G.cut().i===a;k++)G.once(1/24,false);return k})()");f+=1
    if ev("G.mode()")=='cut' and ev("G.cut().i")==i and f in (1,2,3): G.shot(f'{i}_{f}')
print('end',ev('G.mode()'),G.err,G.mem())
G.sheet(cols=3,k=.72);G.end()
