# coming down near the ground: he must stay as low as he goes, never be thrown up again
from h import *
S=json.loads(PRO);S.update(lv=30,rk=4,q=40,eq=[None,None],gl=0,sv=3,fl=1,form=2,wk=6);G=Game(915,412,lvl=0,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.5);ev("G.act('skip')")
ev(f"({D}save().hr=9,{D}put(-150,60),{D}look(2.2,.2))");G.step(.6)
L=lambda:ev(f"[+({D}hero().p.y-Math.max(0,{D}LY({D}hero().p.x,{D}hero().p.z))).toFixed(2),{D}wing.on,+{D}wing.S.toFixed(1),+{D}hero().v.y.toFixed(1)]")
def up(): ev("G.act('chg');G.btn.chg=true");G.step(.55);G.step(.7);ev("G.btn.chg=false");G.step(.5)
def run(n,sec,js,k=.25):
    ev(js);o=[]
    for i in range(int(sec/k)): G.step(k,40);o.append(L())
    print(n,' '.join(f"{q[0]}{'' if q[1] else '*'}" for q in o),'speed',o[-1][2],flush=True)
up();run('up',.5,"1")
# go down in short presses while moving forward
ev("G.mv.y=-1");G.step(.6)
for i in range(7): run('press %d'%i,.2,"G.btn.grd=true",.1);run('  free',1.0,"G.btn.grd=false")
run('skim',6,"1",.5);run('boost low',4,"(G.act('dodge'),G.btn.dodge=true)",.5);run('stop',2.5,"(G.btn.dodge=false,G.mv.y=0)")
if ev(f"{D}wing.on"): run('hover low',1.5,"1")
print('on the ground',ev(f"[{D}hero().gr,{D}wing.on]"))
G.step(.5);up();run('up again',1,"1");run('hold down to land',4,"G.btn.grd=true",.4);ev("G.btn.grd=false");print('landed',ev(f"[{D}hero().gr,{D}wing.on]"))
up();run('stand still, down 1',.7,"G.btn.grd=true",.1);run('  free',2.5,"G.btn.grd=false");print(ev(f"[{D}hero().gr,{D}wing.on]"),G.err);G.end()
