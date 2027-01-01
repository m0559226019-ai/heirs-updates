from h import *
import json
S=json.loads(PRO);S.update(q=0,act={'m':{'s':4,'c':0,'g':[]}},lv=2,rk=0,form=0,fl=0)
G=Game(844,390,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);G.world();G.step(1,30)
print(G.g.evaluate("""async()=>{const D=G.rpg.dbg,h=D.hero(),s=D.save(),sl=t=>new Promise(r=>setTimeout(r,t)),o=[];const st=n=>{for(let i=0;i<n;i++){h.hp=100;G.once(1/30,false)}};const P=()=>{const n=D.npcs.filter(n=>n.m).map(n=>[n.id,+Math.hypot(n.p.x-h.p.x,n.p.z-h.p.z).toFixed(1)]).sort((a,b)=>a[1]-b[1]).slice(0,3);return JSON.stringify([s.q,s.act.m&&s.act.m.s,D.nearL(),G.rpg.busy(),G.mode(),h.p.x.toFixed(1),h.p.z.toFixed(1),n])};
const z=D.npcs.find(n=>n.id==='zahra');D.put(z.p.x+2,z.p.z);for(let i=0;i<20;i++){st(8);await sl(100)}o.push(P());D.use();for(let i=0;i<200&&s.q===0;i++){st(3);if(G.mode()==='talk')document.getElementById('talk').click();await sl(5)}o.push(P());for(let i=0;i<30;i++){st(4);await sl(120);if(i%6===0)o.push(P())}
const m=D.npcs.find(n=>n.id==='omran');D.put(m.p.x+2,m.p.z);for(let i=0;i<20;i++){st(4);await sl(100);if(i%5===0)o.push(P())}return o.join('\\n')}"""));print(G.err);G.shot('p1');G.sheet('/home/claude/work/t/p1.png',cols=1);G.end()
