from h import *
import json
S=json.loads(PRO);S.update(q=7,act={'m':{'s':2,'c':0,'g':[]}},lv=5,rk=0,form=0,fl=0)
G=Game(844,390,lvl=1,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);G.world();G.step(1,30)
print(G.g.evaluate("""async()=>{const D=G.rpg.dbg,L=await import('./land.js'),h=D.hero(),o=[];const R=D.ringAt(D.cur('m'));o.push(JSON.stringify(R.map(r=>r.slice(0,3).map(v=>+v.toFixed(1)))));for(const l of L.colls.values())for(const s of l)if(Math.hypot(s[0]+39,s[1]-64)<14)o.push([s[0].toFixed(1),s[1].toFixed(1),'r'+s[2].toFixed(2),'h'+(s[3]-s[5]).toFixed(1),Array.isArray(s[4])?JSON.stringify(s[4].map(q=>q.slice(0,4).map(v=>+v.toFixed(1)))).slice(0,200):s[4]].join(' '));
for(const a of [0,1,2,3,4,5,6,7]){const x=-38.9+Math.sin(a*.785)*7,z=67+Math.cos(a*.785)*7;D.put(x,z);D.look(Math.atan2(x+38.9,z-67),.2);G.mv.y=-1;let m=9;for(let i=0;i<60;i++){G.once(1/30,false);m=Math.min(m,Math.hypot(h.p.x+38.9,h.p.z-67))}G.mv.y=0;o.push('from '+a+' closest '+m.toFixed(1)+' end '+h.p.x.toFixed(1)+','+h.p.z.toFixed(1))}return o.join('\\n')}"""))
G.ev("G.rpg.dbg.put(-38,58);G.rpg.dbg.look(0.05+3.14159*0,.25)");G.step(.5,30);G.ev("G.rpg.dbg.look(Math.PI,.25)");G.step(1,30);G.shot('a');G.ev("G.rpg.dbg.look(0,.25)");G.step(1,30);G.shot('b');G.sheet('/home/claude/work/t/r7.png',cols=2);print(G.err[:2]);G.end()
