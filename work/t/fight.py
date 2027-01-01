import os; os.environ['GDIR']='/home/claude/work/v10'
from h import *
from fgt import S0
import sys
for b in sys.argv[1].split(','):
    S=S0(66);S.update(hr=10,wd=1);G=Game(480,270,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();ev=G.ev
    ev("""(async()=>{const D=G.rpg.dbg,b='%s';const c=await import('./cast.js'),mm=await import('./mobs.js');await c.need([mm.mobModel(null,b)]);for(const q of D.camps)q.t=1e15;D.clearMobs();let B0=D.BEAST[b]||D.BEAST.kirin;if(B0.x===undefined||B0.gal)B0={...D.BEAST.kirin};D.put(B0.x,B0.z+20);D.spawnMob({...B0,beast:b,nm:b,n:1,ks:['golem'],lv:60,r:B0.g,tmp:'co',on:true,t:0},0);window.MB=D.mobs.find(m=>m.big);window.rdy=1})()"""%b);G.g.wait_for_function('!!window.rdy')
    atk=set()
    for i in range(50):
        ev("(()=>{const D=G.rpg.dbg,h=D.hero();h.hp=100;if(window.MB)MB.hp=Math.max(MB.hp,%s)})()"%('50' if i<46 else '0'))
        G.step(1,30);atk.add(ev("MB.st+':'+MB.atk"))
    r=ev("(()=>{const D=G.rpg.dbg,h=D.hero();return [D.mobs.length,+h.p.distanceTo(MB.p).toFixed(1),+(h.p.y-D.LY(h.p.x,h.p.z)).toFixed(1),MB.big,MB.r,MB.h]})()")
    print(b,sorted(atk)[:30],r,G.err[:4],flush=True);G.end()
