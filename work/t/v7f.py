# flight check: level flight must hold its height, whatever the camera does
from h import *
S=json.loads(PRO);S.update(lv=30,rk=4,q=40,eq=[None,None],gl=0,sv=3,fl=1,form=0);G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(.5);ev("G.act('skip')")
ev(f"({D}save().hr=9,{D}put(10,-30),{D}look(3.1,.2))");G.step(.6)
ev("G.act('chg')");G.step(.55);ev("G.btn.chg=false");G.step(.8);print('on',ev(f"{D}wing.on"),ev(f"{D}hero().p.y"))
def run(n,sec,js):
    ev(js);o=[]
    for i in range(int(sec/.1)):
        G.step(.1);o.append(ev(f"[{D}hero().p.y,{D}wing.S,{D}hero().p.y-Math.max(0,{D}LY({D}hero().p.x,{D}hero().p.z)),G.cam.fov,G.cam.rotation.z]"))
    ys=[q[0] for q in o];print(n,'y %.2f..%.2f'%(min(ys),max(ys)),'speed %.1f'%o[-1][1],'clear min %.1f'%min(q[2] for q in o),'fov %.0f..%.0f'%(min(q[3] for q in o),max(q[3] for q in o)),'stam',ev(f"{D}stam()|0"));
run('climb',1.2,"G.btn.chg=true");run('hold',1.5,"G.btn.chg=false");run('hover',2,"1")
run('fwd look down',3,f"({D}look(3.1,.9),G.mv.y=-1)");run('fwd look up',3,f"({D}look(3.1,-.4),1)");G.shot('a')
run('strafe',2,"(G.mv.y=0,G.mv.x=1)");run('back',2,"(G.mv.x=0,G.mv.y=1)");run('stop',1.5,"G.mv.y=0")
run('boost',4,"(G.mv.y=-1,G.act('dodge'),G.btn.dodge=true)");G.shot('b');run('long',20,"G.btn.dodge=false");run('down',4,"(G.mv.y=0,G.btn.grd=true)");print('landed',ev(f"!{D}wing.on"),G.err);G.shot('c');G.sheet(cols=2,k=.7);G.end()
