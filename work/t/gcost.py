from h import *
import json,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,wb=[],gt={},gf=[1,2,3],gv=1)
G=Game(900,420,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20)
T="(()=>{const l=[];const gl=G.rn.getContext(),px=new Uint8Array(4);for(let i=0;i<3;i++){const t=performance.now();G.once(1/60,true);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);l.push(performance.now()-t)}l.sort((a,b)=>a-b);return [Math.round(l[1]),G.rn.info.render.calls,G.rn.info.render.triangles]})()"
ev(f"{D}put(36,74)");G.step(1.5,20);print('village',{l:(ev(f'G.setLvl({l})'),G.step(.3,20),ev(T))[2] for l in (1,3)})
G.g.evaluate("()=>{G.rpg.dbg.toGalaxy()}")
for i in range(160):
    G.step(.2,6)
    if ev(f"!!{D}rmNow()&&document.getElementById('load').hidden"): break
    time.sleep(.5)
G.step(2,20)
for id in ('hub','a2','draco','malik'):
    o=ev(f"(()=>{{const o={D}galaxy().isles().find(o=>o.id==='{id}');return [o.x,o.z,o.r]}})()");ev(f"{D}put({o[0]+4},{o[1]+o[2]*.6});{D}look(0,.1)")
    for i in range(20): G.step(.2,20);time.sleep(.25)
    print(id,{l:(ev(f'G.setLvl({l})'),G.step(.3,20),ev(T))[2] for l in (1,3)},flush=True);G.shot(id)
print(G.err,G.mem());G.sheet(cols=2);G.end()
