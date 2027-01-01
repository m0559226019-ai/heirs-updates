from h import *
G=Game(960,440,lvl=1,save=PRO);ev=G.ev
ev("void G.go({p:'mirror',e:'kusuf',a:'coast',lv:.3,mf:3,ef:1})");G.g.wait_for_function('G.mode()==="play"',timeout=90000);G.step(.2);ev("G.B().ai=99");G.step(.6);ev("G.P().p.set(-4,0,1);G.B().p.set(6,0,-1);G.P().st='idle';G.ult(G.P())")
t=0
while t<3.0: ev("G.once(1/30,false)");t+=1/30
print(ev("""(()=>{const s=G.stage().G.children.filter(o=>o.isSkinnedMesh);const l=s[0];return JSON.stringify({n:s.length,v:s.map(o=>o.visible),pos:s.map(o=>o.userData.M.elements.slice(12,15).map(x=>+x.toFixed(1))),mw:l&&Array.from(l.matrixWorld.elements).map(x=>+x.toFixed(2)),root:Array.from(G.P().m.root.matrixWorld.elements).map(x=>+x.toFixed(2)),rv:G.P().m.root.visible,pp:G.P().p.toArray(),lay:l&&l.layers.mask,dr:l&&l.geometry.drawRange,rk:l.renderOrder})})()"""))

print(ev("""(()=>{const C=G.stage().G.children.filter(o=>o.isSkinnedMesh),r=G.rn,o=[];const n=()=>{r.info.autoReset=false;r.info.reset();G.once(.0001,true);const c=[r.info.render.calls,r.info.render.triangles];r.info.autoReset=true;return c};o.push(n());C.forEach(l=>l.visible=false);o.push(n());C.forEach(l=>l.visible=true);const l=C[2],b=G.P().m.rig.body;o.push([l.skeleton===b.skeleton,l.geometry===b.geometry,l.material===b.material,l.bindMode,b.bindMode,Array.from(l.bindMatrixInverse.elements).join(),Array.from(b.skeleton.bones[0].matrixWorld.elements).map(x=>+x.toFixed(2)).join()]);return JSON.stringify(o)})()"""))
print(G.err);G.end()
