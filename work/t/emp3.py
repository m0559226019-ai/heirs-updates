exec(open('emp.py').read())
print(G.g.evaluate("""async()=>{const D=G.rpg.dbg,g=D.galaxy(),h=D.hero(),out=[],F=g.veil.userData.F;const {need}=await import('./cast.js');await need(['emperor','king']);window.__hl=[];
for(const [id,mod,n] of [['malik','king',5],['emp','emperor',9]]){D.clearMobs();const o=g.isles().find(o=>o.id===id);h.p.set(o.x+(id==='malik'?4:-F.x*6),o.y+1,o.z+(id==='malik'?0:-F.z*6));for(let i=0;i<50;i++){h.inv=1;h.hp=100;G.once(1/30,false)}
 const m=D.mobs.find(m=>m.m.model===mod);if(!m){out.push(id+' none');continue}const y=m.p.y;out.push([m.cp.nm,'lv',m.lv,'hp',Math.round(m.mx)].join(' '));
 // stand still 60 s, then a plain mover who dodges nothing but keeps walking
 for(const mode of ['still','walk']){for(let i=0;i<60;i++){h.inv=1;h.hp=100;G.once(1/30,false)}window.__hl.length=0;m.hp=m.mx;m.st2=m.st3=0;m.wd=0;const per={},cnt={};let last='',tot=0,errs=0;for(let i=0;i<60*30;i++){h.hp=100;h.dl=0;if(mode==='walk'&&h.st==='idle'){const a=i/30*.55;h.p.x=o.x+Math.cos(a)*9;h.p.z=o.z+Math.sin(a)*9;h.dir.set(-Math.sin(a),0,Math.cos(a))}if(m.st==='strike'&&last!=='strike')cnt[m.atk]=(cnt[m.atk]||0)+1;last=m.st;G.once(1/30,false);const l=window.__hl;while(l.length){const q=l.shift();per[q[3]]=per[q[3]]||[];per[q[3]].push(q[4]);tot+=q[4]}m.al=9}
  out.push(mode+' '+tot+'%/min  '+Object.entries(cnt).map(([k,c])=>k+' x'+c+' hits '+(per[k]||[]).join(',')).join(' | '))}
 // how long the hero needs: every plain blow and skill counted against his health
 const f=D.power?D.power():0;out.push('power '+f)}return out.join('\\n')}"""));print(G.err[:3]);G.end()
