# how heavy a frame is on the software renderer, place by place and level by level; GDIR picks the build
from h import *
import sys
L=[int(x) for x in sys.argv[1].split(',')];G=Game(900,420,lvl=L[0],save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');t0=time.time() if 'time' in globals() else 0;G.world();G.step(.8,30)
V={'village':(-3,24,3.5,.06,9.5),'forest':(40,-70,2.2,.02,8),'lake':(-60,150,1.4,.05,17.2),'oasis':(430,128,3.1,.02,10)}
for l in L:
    ev(f'G.setLvl({l})')
    for k,(x,z,y,p,h) in V.items():
        ev(f"({D}save().hr={h},{D}put({x},{z}),{D}look({y},{p}))");G.step(1.2,20);G.g.wait_for_timeout(200);G.step(.2,20,True)
        r=ev("""()=>{const gl=G.rn.getContext(),p=new Uint8Array(4),o=[];for(let i=0;i<5;i++){const t=performance.now();G.once(1/60,true);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);o.push(performance.now()-t)}o.sort((a,b)=>a-b);G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true);const r=[G.rn.info.render.calls,G.rn.info.render.triangles];G.rn.info.autoReset=true;return [o[2]|0,...r]}""");print(l,k,'ms %d calls %d tris %d'%tuple(r),flush=True)
print(G.mem(),G.err);G.end()
