from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=4,fl=1)
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
print(G.g.evaluate("""async()=>{const D=G.rpg.dbg,s=G.rpg.save(),h=D.hero(),out=[],sl=t=>new Promise(r=>setTimeout(r,t));const NM=['مبتلع الصفير','كاسر الزجاج','سارق النغمة','حارس الرصيف','حامل المفتاح','كاسر الألواح','حابس النَفَس','لصّ النوى','كاتم الرحى','مبتلعة الحُداء','آخر الجوقة','كاتم النداء','ماحي الأسماء','قابض الجرس','ناسجة الكابوس','قاطع الأغنية','حارسة القصاصات','خصم عنتر','مقلق المنارة'];
const all=[];D.MAIN.forEach((q,i)=>q.s.forEach((t,j)=>NM.includes(t.nm)&&all.push(['m',i,j,t])));D.SIDE.forEach((q,i)=>q.s.forEach((t,j)=>NM.includes(t.nm)&&all.push([q.id,i,j,t])));
for(const [w,i,j,t] of all){for(const k in D.run)delete D.run[k];D.clearMobs();s.act={};if(w==='m'){s.q=i;s.act.m={s:j,c:2}}else s.act[w]={s:j,c:2};s.tr=w;const g=D.goal(w);D.put(g.x+9,g.z+9);let m=null,n=0;const dist=Math.hypot(g.x-h.p.x,g.z-h.p.z);
for(;n<60&&!m;n++){for(let k=0;k<10;k++){h.inv=1;h.hp=100;G.once(1/30,false)}m=D.mobs.find(m=>m.mini&&m.cp.tmp===w);if(!m)await sl(150)}
if(!m){out.push(t.nm+' NOT FOUND');continue}const nm=m.nm,mx=Math.round(m.mx),lv=m.lv;const n2=D.mobs.filter(q=>q.cp===m.cp).length;const water=m.p.y.toFixed(1);if(t.nm==='قابض الجرس')window.__keep=1;m.hp=0;m.st='die';m.t=0;for(let k=0;k<90;k++){h.inv=1;h.hp=100;G.once(1/30,false)}const a=s.act[w];out.push([nm,'x'+n2,'y'+water,w==='m'?(s.q>i||a&&a.s>j?'NEXT':'STUCK '+JSON.stringify(a)):(!a||a.s>j?'NEXT':'STUCK')].join(' '))}return out.join('\\n')}"""));print(G.err)
S2=dict(S)
G.end()
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30);G.g.wait_for_timeout(1500);G.step(3,30)
G.g.evaluate("()=>{const D=G.rpg.dbg,s=G.rpg.save();s.q=D.MAIN.findIndex(q=>q.id==='bell2');s.act={m:{s:0,c:0}};s.tr='m';D.clearMobs();const g=D.goal('m');D.put(g.x+11,g.z+11)}")
for i in range(12): G.step(.3,30);G.g.wait_for_timeout(200)
G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.mini);if(m){m.st='stun';m.t=-9;D.look(Math.atan2(h.p.x-m.p.x,h.p.z-m.p.z),.2)}}");G.step(.7,30);G.shot('g1')
G.step(.5,30);G.g.evaluate("()=>{const D=G.rpg.dbg;D.clearMobs();for(const k in D.run)delete D.run[k];G.rpg.save().act.m.c=0;D.dive('m',{k:'dive',th:'frost',rooms:'s',seed:3,l:[],c:1})}");G.g.wait_for_timeout(9000);G.step(2,30);print("dive",ev("[!!G.rpg.dbg.rm(),G.rpg.busy(),G.rpg.dbg.foes(),document.getElementById(\"toast\")&&document.getElementById(\"toast\").textContent]"))
G.g.evaluate("()=>{const D=G.rpg.dbg,o=D.realm.m.rooms[1],h=D.hero();h.p.set(o.x,o.y+.2,o.z+4);h.gr=true}")
for i in range(12): G.step(.3,30);G.g.wait_for_timeout(200)
print(ev("(()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.mini);if(!m)return 'no guard';m.st='stun';m.t=-9;D.look(Math.atan2(h.p.x-m.p.x,h.p.z-m.p.z),.2);return m.nm+' x'+D.mobs.length})()"));G.step(.7,30);G.shot('g2')
for i in range(10):
    ev("(()=>{for(const m of G.rpg.dbg.mobs)if(m.st!=='die'){m.hp=0;m.st='die';m.t=0}})()");G.step(.5,30)
print('gate',ev("G.rpg.dbg.realm.gate"),G.err)
G.sheet('/home/claude/work/new-stones.png',cols=1,k=.9);G.end()
