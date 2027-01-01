# what costs the most: hide one thing at a time
from h import *
import sys
l=int(sys.argv[1]);G=Game(900,420,lvl=l,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');G.world();G.step(.8,30);ev(f'G.setLvl({l})')
V={'village':(-3,24,3.5,.06,9.5),'forest':(40,-70,2.2,.02,8)}
ev("""()=>{window.MS=(n=3)=>{const gl=G.rn.getContext(),p=new Uint8Array(4),o=[];for(let i=0;i<n;i++){const t=performance.now();G.comp.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);o.push(performance.now()-t)}o.sort((a,b)=>a-b);return o[n>>1]|0};
 window.TAG=()=>{const T={};G.scene.traverse(o=>{if(!o.isMesh||!o.material||!o.material.fragmentShader)return;const f=o.material.fragmentShader,v=o.material.vertexShader;const k=f.includes('dirt,slab')?'ground':f.includes('float night;varying vec3 vN,vP,vC')?'arch':f.includes('tc2')?'far':f.includes('leafy')?'leaf':v.includes('tipC')?'grass':f.includes('fl0')||v.includes('fl0')?'flowers':f.includes('uniform float ly,sc')?'plain':f.includes('pal[12]')?'props+people':f.includes('mM;')?'water':f.includes('top,mid')||v.includes('500')?'sky':'other';(T[k]=T[k]||[]).push(o)});return window.TT=T,Object.fromEntries(Object.entries(T).map(([k,v])=>[k,v.length]))}}""")
for k,(x,z,y,p,h) in V.items():
    ev(f"({D}save().hr={h},{D}put({x},{z}),{D}look({y},{p}))");G.step(1.2,20);G.g.wait_for_timeout(200);G.step(.2,20,True);print(k,ev('TAG()'));b=ev('MS(5)');print('all',b,flush=True)
    for t in ev('Object.keys(TT)'):
        r=ev("k=>{const L=TT[k].map(o=>[o,o.layers.mask]);L.forEach(q=>q[0].layers.mask=0);const m=MS();L.forEach(q=>q[0].layers.mask=q[1]);return m}" .replace('k=>',f"(()=>{{const k='{t}';return (()=>").rstrip()+")()})()" if False else f"(()=>{{const L=TT['{t}'].map(o=>[o,o.layers.mask]);L.forEach(q=>q[0].layers.mask=0);const m=MS();L.forEach(q=>q[0].layers.mask=q[1]);return m}})()");print('   without %-14s saves %d'%(t,b-r),flush=True)
    print('   nothing at all',ev("(()=>{const L=[];G.scene.traverse(o=>L.push([o,o.layers.mask]));L.forEach(q=>q[0].layers.mask=0);const m=MS();L.forEach(q=>q[0].layers.mask=q[1]);return m})()"))
print(G.err);G.end()
