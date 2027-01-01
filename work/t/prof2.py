from h import *
G=Game(900,410,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.'
G.world();G.step(1.0,20);ev(f"({D}put(8,58),{D}look(.4,.12))");G.step(1.0,20);G.step(.2,20,True)
print(ev("""()=>{const gl=G.rn.getContext(),pf=new Float32Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);const T=(f,n=3)=>{const l=[];for(let i=0;i<n;i++){const t=performance.now();f();fin();l.push(performance.now()-t)}l.sort((a,b)=>a-b);return l[n>>1]|0};const o={};
 const main=()=>{G.rn.setRenderTarget(G.comp.main);G.rn.clear();G.rn.render(G.scene,G.cam)};main();fin();const land=G.scene.children.find(c=>c.children.length>100);const gr=land.children.filter(c=>c.material&&(c.material.fragmentShader||'').includes('dirt,slab'));const others=G.scene.children.filter(c=>c!==land).concat(land.children.filter(c=>!gr.includes(c)));others.forEach(c=>c.visible=false);o.tiles=gr.length+' shown '+gr.filter(c=>c.visible).length;o.groundOnly=T(main);const m=gr[0].material,src=m.fragmentShader;
 const tryF=(name,f)=>{const n=m.clone();n.uniforms=m.uniforms;n.fragmentShader=f;gr.forEach(c=>c.material=n);main();fin();o[name]=T(main)};
 const head=src.slice(0,src.indexOf('void main()'));tryF('flat colour',head+'void main(){gl_FragColor=vec4(vCo,1.);}');
 tryF('no shadow',src.replace('sh=shade(wp,N0)*(1.-cloudS(p))','sh=1.'));tryF('no haze',src.replace('haze(col,wp)','col'));tryF('no tri',src.replace('if(rk>.01)','if(rk>9.)'));tryF('no path',src.replace('if(ph>.04)','if(ph>9.)'));
 const last=gr[gr.length-1];gr.forEach(c=>c.material=m);last.visible=false;o['without coarse sheet']=T(main);last.visible=true;return o}"""));print(G.err);G.end()
