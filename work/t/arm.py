from h import *
import sys,shutil
D='G.rpg.dbg.';S=json.loads(PRO);S.update(q=200,act={},lv=66,rk=7,form=4,wk=31,wb=['kirin'],up=dict(a=20,h=16,e=12,s=12))
G=Game(900,416,lvl=1,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}clearMobs()")
for i in range(80):
    G.step(.1,20)
    if ev(f"{D}hero().st")=='cine': break
print('starts',i);t=0
for x in [float(q) for q in (sys.argv[1] if len(sys.argv)>1 else '1.2,2.6,3.6,4.1,4.7,5.6,6.1,6.5,7.6,8.6,9.8').split(',')]:
    G.step(x-t,30);t=x;G.shot('%g'%x)
G.step(3,20);print(ev(f"[{D}hero().st,{D}save().ka,{D}save().lk.join(),{D}save().eq.join()]"),G.err);G.shot('after');G.sheet(cols=3,k=.8);shutil.copy('c1.png','c_arm.png');G.end()
