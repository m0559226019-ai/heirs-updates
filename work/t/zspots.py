from h import *
S=json.loads(PRO);S.update(q=999,act={},lv=60,rk=6,form=4,fl=1,wk=30,ka=1,gl=0)
G=Game(900,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs()})()")
V=[('citytop',-95,160,30,14,26,1),('cityring',-95,160,52,30,-40,1),('citylow',-60,176,14,5,14,0),('oldtree',90,-90,30,14,30,1),('pass',190,72,30,14,30,1),('oldfor',140,-150,26,10,26,1),('v2',-170,20,26,12,26,1),('v3',60,-190,26,12,26,1),('graves',-540,210,26,12,26,1)]
for n,x,z,dx,dy,dz,k in V:
    ev(f"G.rpg.dbg.put({x},{z});G.rpg.dbg.clearMobs()");G.step(.6,20);G.g.wait_for_timeout(300)
    y=ev(f"G.rpg.dbg.LY({x},{z})");ev(f"window.FC=[{x+dx},{y+dy},{z+dz},{x},{y+1},{z},52]");G.step(.3,20,True);G.shot(n);print(n,y)
print(G.err[:3]);G.sheet('/home/claude/work/t/zspots.png',3,.6);G.end()
