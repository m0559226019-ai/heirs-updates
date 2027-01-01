import os; os.environ['GDIR']='/home/claude/work/v10'
from h import *
# a brand new game, an old save from the small land, and a visit to every place
G=Game(700,394,lvl=2);G.g.set_default_timeout(0);ev=G.ev;G.world()
for i in range(12): G.step(1,30)
G.shot('new');print('new game',ev("JSON.stringify([G.mode(),G.rpg.dbg.hero().p])"),G.err[:4],flush=True);G.sheet('/tmp/new.png',1);G.end()
from fgt import S0
S=S0(30);S.update(hr=10,pos=[430,150]);S.pop('wd',None);G=Game(480,270,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();ev=G.ev;G.step(1,30);print('old save stands at',ev("JSON.stringify(G.rpg.dbg.hero().p)"))
r=ev("""(async()=>{const L=await import('./land.js'),D=G.rpg.dbg,o={};for(const k in L.PL){const p=L.PL[k];D.put(p.x+3,p.z+3);for(let i=0;i<20;i++)G.once(1/30,false);const h=D.hero().p;o[k]=[+(h.y-L.landY(h.x,h.z)).toFixed(2),+Math.hypot(h.x-p.x,h.z-p.z).toFixed(1),+L.landY(p.x,p.z).toFixed(1)]}return JSON.stringify(o)})()""");print(r)
n=ev("""(()=>{const D=G.rpg.dbg,N=D.npcs?(typeof D.npcs==='function'?D.npcs():D.npcs):[];return JSON.stringify(N.map(n=>[n.id,+(n.p.y-D.LY(n.p.x,n.p.z)).toFixed(1)]).filter(q=>Math.abs(q[1])>.6))})()""");print('npcs off the ground',n);print(G.err[:5]);G.end()
