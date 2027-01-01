from h import *
G=Game(600,280,lvl=2,save=PRO);G.world();G.step(1.5)
JS="""()=>{const m={};G.scene.traverseVisible(o=>{if(!o.isMesh&&!o.isInstancedMesh)return;const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:g.isInstancedBufferGeometry?g.instanceCount:1);const k=(o.isInstancedMesh?'inst ':'')+(o.isSkinnedMesh?'skin ':'')+(o.material.type)+(o.castShadow?' cast':'')+' v'+g.attributes.position.count;const q=m[k]=m[k]||[0,0];q[0]+=n;q[1]++;});return Object.entries(m).sort((a,b)=>b[1][0]-a[1][0]).slice(0,22).map(([k,v])=>k+' '+Math.round(v[0]/1000)+'k x'+v[1])}"""
print('\n'.join(G.ev(JS)));G.end()
