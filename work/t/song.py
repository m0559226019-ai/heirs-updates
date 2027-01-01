from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=4,fl=1)
G=Game(1000,460,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
L=json.loads(G.g.evaluate("async()=>{const s=await import('./saga.js');const o=[];s.MAIN.forEach((q,i)=>q.s.forEach((t,j)=>{if(t.k==='seq')o.push(['seq',i,j,t.at,t.c]);if(t.rooms&&t.rooms.includes('s'))o.push(['realm',i,j,t.rooms])}));return JSON.stringify(o)}"))
print(L)
BOT="""async([sec,slow])=>{const D=G.rpg.dbg,h=D.hero(),r=()=>{const v=Object.values(D.run).find(r=>r.song);return v&&v.song};let s=r(),t=0,log=[],last='';
 while(t<sec){s=r();if(!s){log.push(t.toFixed(1)+' done');break}const c=JSON.stringify([s.on,s.i,s.n,s.miss,s.chord]);if(c!==last){log.push(t.toFixed(1)+c);last=c}
 const rr=Object.values(D.run).find(r=>r.song),l=s.lit()||(s.on?null:rr.s[0]);if(l&&!(slow&&Math.random()<slow)){const dx=l.p.x-h.p.x,dz=l.p.z-h.p.z,d=Math.hypot(dx,dz);if(d>1.9){const v=6.2/30;h.p.x+=dx/d*Math.min(v,d-1.7);h.p.z+=dz/d*Math.min(v,d-1.7);h.dir.set(dx/d,0,dz/d)}else{h.dir.set(dx/d,0,dz/d);G.act('hit')}}G.once(1/30,false);t+=1/30;if(D.realm.m===undefined||!D.rm){for(const q of D.camps)q.t=1e15;if(!D.mobs.every(m=>m.cp.tmp==='rm'))D.clearMobs()}}log.push('end '+[h.st,D.foes?JSON.stringify(typeof D.foes==='function'?D.foes():D.foes):0,s&&s.cool.toFixed(1),s&&s.wait.toFixed(2),document.querySelector('#dlg,.dlg')&&document.body.className]);return log.join('\\n')}"""
q=[x for x in L if x[0]=='seq']
for mode,slow in ((0,0),(1,.8)):
    x=q[0]
    if mode: G=Game(1000,460,lvl=1,save=json.dumps(S));G.names=N;G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
    ev("(()=>{const s=G.rpg.save();s.q=%d;s.act={m:{s:%d,c:0}};s.tr='m'})()"%(x[1],x[2]));G.step(.5,30)
    ev("(()=>{const D=G.rpg.dbg;const w=G.rpg.save();})()")
    g=ev("(()=>{const D=G.rpg.dbg;return Object.keys(D)})()") if not mode else 0
    pass
    ev("(async()=>{const D=G.rpg.dbg,{PL}=await import('./saga.js').catch(()=>({}));})()")
    G.g.evaluate("()=>{const D=G.rpg.dbg,p=D.goal('m');D.put(p.x+5,p.z+5)}");G.step(1,30)
    G.g.evaluate("async()=>{const D=G.rpg.dbg;for(let i=0;i<40;i++){for(const q of D.camps)q.t=1e15;D.clearMobs();G.once(1/30,false)}}")
    if not mode:
        G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),r=Object.values(D.run).find(r=>r.song);h.dir.set(r.s[0].p.x-h.p.x,0,r.s[0].p.z-h.p.z).normalize();D.look(Math.atan2(h.p.x-r.s[0].p.x,h.p.z-r.s[0].p.z),.3)}")
        G.step(3,30);G.g.wait_for_timeout(1500);G.step(3,30);G.shot('idle')
        G.g.evaluate(BOT,[1.2,0]);G.step(.3,30);G.shot('lit');G.g.evaluate(BOT,[.9,0]);G.shot('go');
    print(G.g.evaluate(BOT,[90,slow]));print(ev("JSON.stringify([G.rpg.save().q,G.rpg.save().act])"),G.err);N=G.names;mode or G.end()
G.g.evaluate("async()=>{const D=G.rpg.dbg,s=G.rpg.save();G.rpg.save().act.m.c=0;D.dive('m',{k:'dive',th:'void',rooms:'s',seed:3,l:[],c:1})}");__import__('time').sleep(6);G.step(3,30)
print(ev("(()=>{const D=G.rpg.dbg,m=D.realm.m;return m?m.rooms.map(r=>r.k+(r.song?'*':'')+r.open).join():'no realm'})()"))
RB=BOT.replace("const r9=0","").replace("r=()=>{const v=Object.values(D.run).find(r=>r.song);return v&&v.song}","R9=()=>{const o=D.realm.m&&D.realm.m.rooms.find(o=>o.song);return o&&!o.open?{song:o.song,s:o.st}:null},r=()=>{const v=R9();return v&&v.song}").replace("rr=Object.values(D.run).find(r=>r.song)","rr=R9()")
G.g.evaluate("()=>{const D=G.rpg.dbg,o=D.realm.m.rooms.find(o=>o.song);D.realm.m.i=o.i;const h=D.hero();h.p.set(o.x,o.y+.2,o.z);h.v.set(0,0,0);h.gr=true}");G.step(1,30)
G.g.evaluate(RB,[2.0,0]);G.shot('realm');print(G.g.evaluate(RB,[90,.6]));G.step(1,30);print(ev("G.rpg.dbg.realm.gate"),G.err)
G.sheet('/home/claude/work/t/song.png',cols=2,k=.9);G.end()
