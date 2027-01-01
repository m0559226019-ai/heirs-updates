exec(open('holy.py').read().split("if __name__")[0])
def info(n): G.step(.5,30);G.ev("G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true)");print(n,ev("[G.rn.info.render.calls,G.rn.info.render.triangles,G.rn.info.memory.textures]"),G.mem());ev("G.rn.info.autoReset=true")
info('galaxy')
for b in ('d1','d2','d3','d4'):
    ev(f"(()=>{{const o=G.rpg.dbg.galaxy().isles().find(o=>o.id==='{b}'),h=G.rpg.dbg.hero();h.p.set(o.x,o.y+2,o.z+o.r*.45);h.inv=9e9;G.rpg.dbg.look(0,.14)}})()")
    for i in range(50):
        G.step(.2,20);G.g.wait_for_timeout(150)
        if ev(f"G.rpg.dbg.mobs.some(m=>m.cp.isl&&m.cp.isl.id==='{b}')"): break
    G.step(.8,30);G.shot(b);print(b,ev("JSON.stringify(G.rpg.dbg.mobs.map(m=>[m.k,m.big,m.lv]))"));ev("G.rpg.dbg.clearMobs()")
# walk the new roads
print('roads',ev("""(()=>{const g=G.rpg.dbg.galaxy(),I=g.isles(),bad=[];for(const [p,q] of [['a3','d1'],['a4','d2'],['b2','d3'],['b3','d4']]){const A=I.find(o=>o.id===p),B=I.find(o=>o.id===q);let hole=0,prev=null,step=0;for(let u=0;u<=1;u+=.004){const y=g.y(A.x+(B.x-A.x)*u,A.z+(B.z-A.z)*u);if(y<-500)hole++;else{if(prev!==null)step=Math.max(step,Math.abs(y-prev));prev=y}}bad.push([p,q,hole,step.toFixed(2)])}return JSON.stringify(bad)})()"""))
ev("G.rpg.dbg.clearMobs();(()=>{const o=G.rpg.dbg.galaxy().isles()[0];G.rpg.dbg.hero().p.set(o.x,o.y+1,o.z)})()");G.step(1,30);ev("void G.rpg.dbg.cross(true)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.holy()&&G.rpg.dbg.holy().on");G.step(6,30);info('holy');G.shot('holyhub')
print('roads3',ev("""(()=>{const g=G.rpg.dbg.holy(),I=g.isles(),bad=[];const R=[['hub','s_salaf'],['hub','h1'],['h1','s_lahab'],['hub','h2'],['h2','s_jabal'],['s_lahab','h3'],['h3','s_jalid'],['s_jabal','h4'],['h4','s_riyah'],['s_salaf','s_zalam'],['s_zalam','s_zaman'],['s_jalid','s_zaman'],['s_riyah','s_zaman']];for(const [p,q] of R){const A=I.find(o=>o.id===p),B=I.find(o=>o.id===q);let hole=0,prev=null,step=0;const n=600;for(let i=0;i<=n;i++){const u=i/n,y=g.y(A.x+(B.x-A.x)*u,A.z+(B.z-A.z)*u);if(y<-500)hole++;else{if(prev!==null)step=Math.max(step,Math.abs(y-prev));prev=y}}let blk=0;const V=G.cam.position.constructor;for(let i=0;i<=n;i++){const u=i/n,x=A.x+(B.x-A.x)*u,z=A.z+(B.z-A.z)*u,y=g.y(x,z);if(y<-500)continue;const v=new V(x,y,z);g.push(v,.4);if(Math.hypot(v.x-x,v.z-z)>.01)blk++}bad.push([p,q,hole,step.toFixed(2),blk])}return JSON.stringify(bad)})()"""))
print('home',ev("void G.rpg.dbg.cross(false)"));wait("G.rpg.dbg.rmNow()===G.rpg.dbg.galaxy()&&G.rpg.dbg.galaxy().on");print('in galaxy',ev("G.rpg.dbg.galaxy().on"));print(G.err[:5]);G.sheet('/home/claude/work/t/w3t.png',2,.7);G.end()
