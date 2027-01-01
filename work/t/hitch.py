from h import *
G=Game(960,440,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(2)
for l in (1,0):
    ev(f'G.setLvl({l})');G.step(1,30,True) if 0 else None
    print(l,ev("""(()=>{const r=G.rn;r.info.autoReset=false;const D=G.rpg.dbg,o=[];D.put(8,58);for(let i=0;i<900;i++){const h=D.hero();G.mv.y=-1;const x=8+i*.22,z=58-i*.12;h.p.x=x;h.p.z=z;G.once(1/30,false)
 if(i%1==0){r.info.reset();const f=G.comp.render;G.comp.render=()=>{};const g=r.renderBufferDirect;let c=0,t=0;r.renderBufferDirect=(a,b,ge,m,ob,gr)=>{c++;const n=Math.min(ge.drawRange.count,ge.index?ge.index.count:ge.attributes.position.count);t+=(gr?gr.count:n)/3*(ob.isInstancedMesh?ob.count:ge.isInstancedBufferGeometry?ge.instanceCount:1)};G.once(1e-4,true);r.renderBufferDirect=g;G.comp.render=f;o.push([i,c,t/1e3|0])}}G.mv.y=0;const s=[...o].sort((a,b)=>b[2]-a[2]);return JSON.stringify({top:s.slice(0,8),median:s[s.length>>1]})})()"""))
print(G.err);G.end()
