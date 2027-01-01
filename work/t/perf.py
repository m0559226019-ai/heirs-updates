# where do the freezes come from? counts work done in the middle of play and times each part of a frame
import h;from h import *
import sys
lvl=int(sys.argv[1]) if len(sys.argv)>1 else 1
G=Game(915,412,lvl=lvl,save=PRO);ev=G.ev;D='G.rpg.dbg.'
ev(r"""()=>{const gl=G.rn.getContext(),C=window.CNT={prog:0,tex:0,buf:0,log:[]};const w=(n,k)=>{const f=gl[n].bind(gl);gl[n]=(...a)=>{C[k]++;return f(...a)}};const lp=gl.linkProgram.bind(gl);gl.linkProgram=p=>{C.prog++;const f=gl.getShaderSource(gl.getAttachedShaders(p)[1]),v=gl.getShaderSource(gl.getAttachedShaders(p)[0]);const tag=['dirt,slab','cA,mA','shal,deep','ly,sc','uvR','lmap','hairS','c0,c1,c2','tipC','fogC;varying vec3 c','mN','DIFFUSE','vF;void','inkW','L-1.2','fxT','nz;varying vec2 u;varying float f','LEAF','gl_FragColor=vec4(1.)'].filter(t=>f.includes(t)||v.includes(t)).join('|');C.log.push(tag+(v.includes('#define USE_SKINNING')?' skin':'')+(v.includes('#define USE_INSTANCING\n')?' inst':'')+(v.includes('USE_MORPHTARGETS\n')?' morph':'')+' '+f.slice(-90).replace(/\s+/g,' '));return lp(p)};w('texImage2D','tex');w('texStorage2D','tex');w('bufferData','buf');}""")
def cnt(name):
    c=ev("(()=>{const c={...CNT};CNT.log=[];CNT.prog=CNT.tex=CNT.buf=0;return c})()");l=c.pop('log');print('%-26s'%name,c);[print('      ',x) for x in l] if name not in('loading the world','first second in village') else 0;return c
G.world();G.g.wait_for_function('document.getElementById("load").hidden',timeout=120000);cnt('loading the world');G.step(1.0,30,True);cnt('first second in village')
ev(f"{D}look(2.2,.2)");G.step(.6,30,True);cnt('turn around')
ev(f"(()=>{{const q={D}camps.find(q=>q.r==='valley'&&q.ks.includes('hound')&&!q.beast);{D}save().lv=6;{D}put(q.x+5,q.z+5);{D}look(.8,.2)}})()")
for i in range(8): G.step(.3,20,True);G.g.wait_for_timeout(120)
cnt('monsters appear')
near=f"(()=>{{const h={D}hero(),m={D}mobs.filter(m=>m.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p))[0];if(m){{h.p.set(m.p.x+2.2,m.p.y,m.p.z);{D}mobs.forEach(o=>o.hp=o.mx=4000);}}h.hp=100}})()"
ev(near)
for k in range(5): ev("G.act('hit');G.btn.hit=false");G.step(.24,30,True)
cnt('first combo');ev(f"{D}hero().en=100;G.act('beam')");G.step(1.6,30,True);cnt('first beam');ev(f"{D}hero().maxForm=3;{D}hero().core=100;G.act('form')");G.step(2,30,True);cnt('first transformation')
# javascript time per part, no drawing cost of the software renderer in it
T=ev("""()=>{const r={};const wrap=(o,n,k)=>{const f=o[n];o[n]=function(...a){const t=performance.now(),q=f.apply(this,a);r[k]=(r[k]||0)+performance.now()-t;return q}};for(const n of['tick','frame','camera','hud'])wrap(G.rpg,n,n);wrap(G.comp,'render','draw');const m0=performance.memory?performance.memory.usedJSHeapSize:0,t0=performance.now(),N=240;for(let i=0;i<N;i++)G.once(1/60,true);const T=performance.now()-t0;for(const k in r)r[k]=+(r[k]/N).toFixed(3);r.total=+(T/N).toFixed(3);r.progs=G.rn.info.programs.length;return r}""")
print('ms per frame in javascript (fight, %d monsters):'%ev(D+'mobs.length'),T)
A=ev("""async()=>{const gl=G.rn.getContext(),p=new Uint8Array(4),o=[];for(let i=0;i<12;i++){const t=performance.now();G.once(1/60,true);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);o.push(performance.now()-t)}o.sort((a,b)=>a-b);return o[5]}""")
print('whole frame on the software renderer: %.0f ms'%A);print('info',ev("(()=>{G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true);return [G.rn.info.render.calls,G.rn.info.render.triangles]})()"));print('err',G.err);G.end()
