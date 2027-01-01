from h import *
import sys
G=Game(900,410,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');G.world();G.step(1,30)
for n,(x,z,y) in {'village':(8,58,.4),'caravan':(430,175,.3)}.items():
    ev(f"({D}put({x},{z}),{D}look({y},.12))");G.step(1.2,20);G.g.wait_for_timeout(200);G.step(.4,20);ev('G.setLvl(1)')
    for i in range(12): ev('G.once(.016,false)')
    r=ev("""(()=>{const o={},rn=G.rn,f0=rn.renderBufferDirect;rn.renderBufferDirect=function(c,s,g,m,ob,gr){const n=(g.drawRange.count<1e9?g.drawRange.count:(g.index?g.index.count:g.attributes.position.count))/3*(ob.isInstancedMesh?ob.count:1);let q=ob,nm='';while(q&&!nm){nm=q.name||q.userData.n||'';q=q.parent}const k=(rn.getRenderTarget()&&rn.getRenderTarget().width===rn.getRenderTarget().height?'SH ':'')+(nm||g.name||g.type)+(ob.isInstancedMesh?' x'+ob.count:'')+' '+(g.attributes.position.count);(o[k]=o[k]||[0,0]);o[k][0]+=n;o[k][1]++;return f0.apply(this,arguments)};G.once(.016,true);rn.renderBufferDirect=f0;return Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,34).map(([k,v])=>k+': '+(v[0]/1000).toFixed(1)+'k in '+v[1])})()""");print('==',n);[print('  ',q) for q in r]
print(G.err);G.end()
