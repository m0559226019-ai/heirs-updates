from h import *
G=Game(700,330,lvl=3,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30);ev("G.startAudio()")
print(G.g.evaluate("""async()=>{const {speech}=await import('./say.js'),{MAIN,SIDE,NPC}=await import('./saga.js'),{TALES}=await import('./tales.js');await speech.ready;let n=0,ok=0;const miss=[];const w=o=>{if(Array.isArray(o)){if(o.length>=2&&typeof o[0]==='string'&&typeof o[1]==='string'&&(NPC[o[0]]||['me','star','kusuf','saqr','nowara','sakhr','ramad'].includes(o[0]))){n++;speech.has(o[0],o[1])?ok++:miss.push(o)}else o.forEach(w)}else if(o&&typeof o==='object')Object.values(o).forEach(w)};w(MAIN);w(SIDE);w(TALES);const d=speech.play('me','وأنا؟');await new Promise(r=>setTimeout(r,900));const t=speech.talking;return [n,ok,miss.slice(0,8),d,t]}"""))
ev(D+"dive&&0");n=ev(f"(()=>{{const l={D}MAIN[0].s[0].l||{D}MAIN[0].s[0].d;return JSON.stringify(l&&l[0])}})()");print(n)
i=ev(f"{D}npcs.findIndex(n=>n.id===({D}cur('m')||{{}}).n)");print('npc',i)
if i>=0:
    ev(f"(()=>{{const p={D}npcs[{i}].p;{D}put(p.x+1.5,p.z+1.5)}})()");G.step(1,30);ev(D+"use()");G.step(.2);G.g.wait_for_timeout(900);print(ev("[G.mode(),document.getElementById('tt').textContent]"),G.g.evaluate("async()=>(await import('./say.js')).speech.talking"))
print(G.err);G.end()
