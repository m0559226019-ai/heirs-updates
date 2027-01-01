from h import *
import sys,time
G=Game(1100,500,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');ev('G.setLvl(1)')
t=time.time();G.world();print('world load',round(time.time()-t,1));G.step(1.2,30)
def at(x,z,y,p,n,hr=9):
    ev(f"({D}save().hr={hr},{D}put({x},{z}),{D}look({y},{p}))");G.step(1.0,20);G.g.wait_for_timeout(300);ev("document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'");G.step(.3);G.shot(n)
V={'village':(8,58,.4,.12),'hill':(60,-40,2.6,.05),'lake':(-60,150,1.4,.10,17.4),'desert':(436,132,2.9,.12),'coast':(100,492,3.6,.12),'tower':(-440,75,1.6,.06,17),'frost':(-118,-392,.3,.10),'void':(330,-330,-1.0,.08)}
for k in (sys.argv[1:] or V): at(*V[k][:4],k,*V[k][4:])
A=ev("""()=>{const gl=G.rn.getContext(),p=new Uint8Array(4),o=[];for(let i=0;i<8;i++){const t=performance.now();G.once(1/60,true);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);o.push(performance.now()-t)}o.sort((a,b)=>a-b);return o[3]|0}""");print('software frame ms',A)
print('info',ev("(()=>{G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true);const r=[G.rn.info.render.calls,G.rn.info.render.triangles];G.rn.info.autoReset=true;return r})()"))
G.sheet(k=.85);print(G.err);G.end()
