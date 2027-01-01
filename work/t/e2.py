from h import *
G=Game(600,270,lvl=1,save=PRO);ev=G.ev;ev('G.lowres=1');ev('G.setLvl(1)')
G.g.on('console',lambda m:print('MSG',m.type,m.text[:600]))
print(ev("""()=>{const gl=G.rn.getContext(),o=[];const e=()=>{let x;while((x=gl.getError()))o.push(x)};e();G.once(1/60,true);e();const R=G.comp.main,b=new Uint16Array(4*4);
 G.rn.setRenderTarget(R);o.push('fb '+gl.checkFramebufferStatus(gl.FRAMEBUFFER)+' '+gl.FRAMEBUFFER_COMPLETE);const f=new Float32Array(4);const rd=(x,y)=>{gl.readPixels(x,y,1,1,gl.RGBA,gl.FLOAT,f);return [...f].map(v=>+v.toFixed(3)).join(',')};o.push('main '+rd(100,200)+' | '+rd(300,60)+' | '+rd(500,230));e();
 o.push('vp '+JSON.stringify(R.viewport)+' '+R.width+'x'+R.height+' cam '+G.cam.position.toArray().map(v=>v.toFixed(2)));o.push('info '+JSON.stringify(G.rn.info.render)+' progs '+G.rn.info.programs.length);o.push('fade '+G.comp.U.fade.value+' dark '+G.comp.U.dark.value+' rs '+G.comp.U.rs.value);
 return o}"""));print(G.err);G.end()
