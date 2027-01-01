src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0]
body='''
    w=lambda ms:g.wait_for_timeout(ms); D='G.rpg.dbg.'; ev=g.evaluate
    ev("document.getElementById('tb').click()");w(900);shot('tales');ev("document.querySelectorAll('#tlL .row')[1].click()");w(300);shot('tale');ev("document.getElementById('tlX').click()");w(200);ev("document.getElementById('tlX').click()");w(300)
    ev("document.getElementById('tw2').click()");w(900);shot('tower');ev("document.getElementById('tlX').click()");w(300)
    ev("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(1500)
    ev("window.requestAnimationFrame=()=>0")  # stop drawing: the bot drives the logic itself
    r=ev("""async()=>{const D=G.rpg.dbg,out=[],S=()=>D.save(),wait=ms=>new Promise(r=>setTimeout(r,ms));const {MAIN,SIDE,LATE}=await import('./saga.js');let talks=0,guard=0,pick=0;
      const clickAll=async()=>{let n=0;while(G.mode()==='talk'&&n++<80){const p=document.querySelectorAll('#tc .pickl');if(p.length)p[pick++%p.length].click();else document.getElementById('talk').click();await 0;}if(n>79)out.push('talk stuck '+S().q);talks++;};
      const doStep=async(id)=>{const st=D.cur(id),q=id==='m'?MAIN[S().q]:SIDE.find(x=>x.id===id),tag=(q.id||q.t)+' '+st.k;let p;try{p=D.goal(id);}catch(e){out.push('goal '+tag+' '+e.message);}if(!p&&st.k!=='kill')out.push('no goal '+tag);const h=D.hero();h.hp=100;
        const q0=S().q,s0=S().act[id]&&S().act[id].s;if(st.k==='talk'){if(id!=='m'||1){for(const k in S().act)if(k!==id&&D.cur(k)&&D.cur(k).k==='talk'&&D.cur(k).n===st.n)return D.adv(k);}D.speak(st.n);await clickAll();}else if(st.k==='go'){D.put(p.x,p.z);D.mobs.length=0;G.rpg.tick(.21,true);await clickAll();}else if(st.k==='light'){S().sh.includes(st.s)||S().sh.push(st.s);G.rpg.tick(.21,true);}else if(st.k==='beast'){S().be.push(st.b);G.rpg.tick(.21,true);}else if(st.k==='look'){for(let i=0;i<st.c;i++){const l=D.items()[id];if(!l||!l.l.length){D.put(p.x,p.z);G.rpg.tick(.21,true);}const o=D.items()[id].l[0].p;h.p.set(o.x,o.y-1,o.z);G.rpg.tick(.02,true);G.rpg.tick(.21,true);await clickAll();if(!S().act[id]||S().act[id].s!==s0)break;}}else D.adv(id);
        const a=S().act[id];if(a&&S().q===q0&&a.s===s0){out.push('stuck '+tag+' mode '+G.mode());D.adv(id);}guard++;};
      const t0=performance.now();let lvls=[];while(S().q<MAIN.length&&guard<600){const q=S().q;for(const s of SIDE)if(q>=s.need&&!S().done.includes(s.id)&&!S().act[s.id]){D.speak(s.n);await clickAll();if(!S().act[s.id]){S().act[s.id]={s:0,c:0};}while(S().act[s.id]&&guard<600)await doStep(s.id);}while(S().act.m&&S().q===q&&guard<600)await doStep('m');lvls.push(S().lv);if(q%8===0)await wait(5);}
      return {out,q:S().q,of:MAIN.length,done:S().done.length,sides:SIDE.length,talks,guard,lvls:lvls.join(' '),lv:S().lv,gl:S().gl,ms:performance.now()-t0|0};}""")
    print(r)
    b.close()
'''
exec(head+body)
