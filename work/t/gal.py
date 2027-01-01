from h import *
import sys,json
N=int(sys.argv[1]) if len(sys.argv)>1 else 9
S=json.loads(PRO) if isinstance(PRO,str) else dict(PRO);S['q']=300;S['act']={};S['lv']=62;S['rk']=7;S['form']=4
G=Game(1100,620,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
print(ev(f"[{D}save().q,{D}save().lv,{D}save().rk]"))
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
ev(f"{D}put(36,74)");G.step(.6,30);ev(hide)
cam=lambda p,l,f=52:f"(()=>{{const c=G.cam;c.position.set({p[0]},{p[1]},{p[2]});c.lookAt({l[0]},{l[1]},{l[2]});c.fov={f};c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()}})()"
if N>8: G.shot('gate',js="(()=>{const c=G.cam,h=G.rpg.dbg.hero().p;c.position.set(h.x-12,h.y+3,h.z-4);c.lookAt(38,h.y+4,92);c.fov=52;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()")
G.g.evaluate("()=>{G.rpg.dbg.toGalaxy()}")
import time
for i in range(60):
    G.step(.2,6)
    if ev(f"!!({D}rmNow()&&{D}rmNow().gal)") : break
    time.sleep(.5)
print(G.err);print(ev('G.rpg.dbg.galaxy().isles()&&1'));print('in',ev(f"!!{D}rmNow()"));G.step(2.2,20);ev(hide);ev(f"{D}hero().inv=9e9")
I={o['id']:o for o in ev(f"{D}galaxy().isles().map(o=>({{id:o.id,x:o.x,y:o.y,z:o.z,r:o.r}}))")}
def at(id,dx=0,dz=0):
    o=I[id];ev(f"{D}put({o['x']+dx},{o['z']+dz})");G.step(.4,20)
    for i in range(16): time.sleep(.5);G.step(.1,20)
    G.step(1.2,20);ev(hide);ev(f"{D}hero().inv=9e9")
G.shot('play')
H=I['hub'];G.shot('over',js=cam((H['x']+70,H['y']+34,H['z']+90),(H['x']-60,H['y']+22,H['z']-120),58))
G.shot('hole',js=cam((H['x']-6,H['y']+9,H['z']+30),(H['x']-380,H['y']+60,H['z']+130),50));G.shot('sky',js=cam((H['x'],H['y']+3,H['z']+20),(H['x']-150,H['y']+260,H['z']-260),66))
if N>4:
    at('a2',0,14);G.shot('a2')
    at('draco',0,40);G.step(1,20);d=I['draco'];G.shot('draco',js=cam((d['x']+34,d['y']+7,d['z']+44),(d['x'],d['y']+14,d['z']-8),56))
    at('malik',40,8);G.step(1,20);d=I['malik'];G.shot('malik',js=cam((d['x']+40,d['y']+6,d['z']+18),(d['x']-20,d['y']+9,d['z']),56))
    at('b4',22,6);G.shot('haris')
G.sheet(k=.9);print(G.err);G.end()
