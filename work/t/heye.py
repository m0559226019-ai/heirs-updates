from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=80,rk=6,form=4,fl=1,wk=30,lk=['dawn','vthunder'],eq=['vthunder','dawn',None],wb=['kirin','fenix'],ka=1,gv=1,hv=1,gl=0)
G=Game(700,500,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(2,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(300,60)})()");G.step(1,30)
for i in range(3):
    ev("(()=>{const h=G.rpg.dbg.hero(),e=h.m.by.head.matrixWorld.elements,x=e[12],y=e[13]+.06,z=e[14],l=Math.hypot(e[8],e[10]);window.FC=[x+e[8]/l*1.6+.12,y+.02,z+e[10]/l*1.6,x,y+.01,z,15]})()");G.step(.23,30,True);G.shot('e%d'%i)
print(G.err);G.sheet('/home/claude/work/t/heye.png',3,.9);G.end()
