# play the tale from the menu: check that it opens, then watch the filmed parts
from h import *
import sys
S=json.loads(PRO);S.update(q=999,act={},lv=79,rk=7,form=4,fl=1,wk=30,ka=1,gv=1,hv=1,gl=100,gf=[0,1,2,3,4],lk=['karm','dawn','vthunder'],eq=['karm','dawn','vthunder'],wb=['kirin','fenix','draco','malik','emperor','salaf','zalam','lahab','jalid','jabal','riyah','zaman'],up=dict(a=24,h=22,e=16,s=16),pos=[6,52])
Z=None
ST=sys.argv[1] if len(sys.argv)>1 else ''
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30);ev("G.rpg.save().q=G.rpg.dbg.MAIN.length")
def wait(c,n=200,dt=.1):
    for i in range(n):
        if ev(c): return True
        G.g.wait_for_timeout(120);G.step(dt,20)
    print('TIMEOUT',c);return False
def film(name,every=1.6,n=40,shots=True):
    k=0
    if not wait("G.mode()==='cut'",260): return
    while ev("G.mode()==='cut'") and k<n*3:
        G.step(every,30)
        if shots and ev("G.mode()==='cut'"): G.shot('%s_%02d'%(name,k))
        k+=1
    print(name,'shots',k,'mode',ev("G.mode()"),G.err[:4],flush=True)
print('open',ev("JSON.stringify(G.rpg.zo())"));ev("void G.rpg.zGo()");wait("G.rpg.zo().on&&G.rpg.dbg.hero().id==='zohan'");G.g.wait_for_timeout(1500);G.step(.3,20);print('in',ev("[G.rpg.dbg.hero().id,G.rpg.save().lv,JSON.stringify(G.rpg.save().act)]"),G.err[:4],flush=True)
if ST:
    ev("(()=>{const s=G.rpg.save(),i=+'%s';s.act={};const Q=['z1','z2','z3','z4','z5','z6','z7','z8','z9','z10','z11','z12','z13'];s.done=Q.slice(0,i-1);s.act[Q[i-1]]={s:+'%s'||0,c:0};s.tr=Q[i-1];s.zc=-1;s.lv=[1,1,1,1,3,6,9,12,15,19,23,28,33][i-1];s.rk=[0,0,0,0,1,2,3,4,5,5,6,6,6][i-1];s.form=i>5?1:0;s.lk=i>5?['abyss']:[];s.eq=[i>5?'abyss':null,null,null]})()"%(ST,sys.argv[2] if len(sys.argv)>2 else 0))
if len(sys.argv)>4: ev("G.rpg.dbg.put(%s,%s)"%(sys.argv[3],sys.argv[4]));G.step(.5,30)
film('f'+(ST or '1'));G.sheet('/home/claude/work/t/ztale%s.png'%(ST+(sys.argv[2] if len(sys.argv)>2 else '') or '1'),4,.55);G.end()
