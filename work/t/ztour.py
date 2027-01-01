# live through the whole tale of Zohan by machine: python ztour.py [quest] [step]
from h import *
import sys,time
S=json.loads(PRO);S.update(q=999,act={},lv=79,rk=7,form=4,fl=1,wk=30,ka=1,gv=1,hv=1,gl=100,gf=[0,1,2,3,4],lk=['karm','dawn','vthunder'],eq=['karm','dawn','vthunder'],wb=['kirin','fenix','draco','malik','emperor','salaf','zalam','lahab','jalid','jabal','riyah','zaman'],up=dict(a=24,h=22,e=16,s=16),pos=[6,52])
ST=int(sys.argv[1]) if len(sys.argv)>1 else 1;SS=int(sys.argv[2]) if len(sys.argv)>2 else 0;LIM=float(sys.argv[3]) if len(sys.argv)>3 else 540
t0=time.time()
G=Game(760,350,lvl=2,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30);ev("G.rpg.save().q=G.rpg.dbg.MAIN.length");main0=ev("JSON.stringify(G.rpg.save())")
ev("void G.rpg.zGo()")
for i in range(200):
    if ev("G.rpg.zo().on&&G.rpg.dbg.hero().id==='zohan'"): break
    G.g.wait_for_timeout(100);G.step(.1,20)
G.g.wait_for_timeout(1500);G.step(.3,20)
if ST>1 or SS: ev("(()=>{const s=G.rpg.save(),i=%d;s.act={};const Q=['z1','z2','z3','z4','z5','z6','z7','z8','z9','z10','z11','z12','z13'];s.done=Q.slice(0,i-1);s.act[Q[i-1]]={s:%d,c:0};s.tr=Q[i-1];s.zc=%d;s.lv=[1,1,1,2,4,7,10,13,15,19,23,28,33][i-1];s.rk=[0,0,0,0,1,2,3,4,5,5,6,6,6][i-1];s.form=i>8?2:i>5?1:0;s.lk=i>5?['abyss']:[];s.eq=[i>5?'abyss':null,null,null]})()"%(ST,SS,-1 if SS==0 else [0,1,2,3,4,4,5,5,6,6,7,8,9][ST-1]))
STEP="""async()=>{const D=G.rpg.dbg,s=D.save(),h=D.hero(),m=G.mode(),$=i=>document.getElementById(i),sl=t=>new Promise(r=>setTimeout(r,t)),vis=e=>e&&!e.hidden;
const st=(n)=>{for(let i=0;i<n;i++){h.hp=100;G.once(1/20,false)}};
const id=Object.keys(s.act)[0]||'-',c=id!=='-'&&D.cur(id),tag=id+'.'+(s.act[id]||{}).s;let did='';
if(m==='cut'){st(24)}
else if(m==='talk'&&!$('fin').hidden){did='fin';$('fiG').click();st(6)}
else if(m==='talk'){const p=document.querySelectorAll('#tc .pickl');p.length?p[0].click():$('talk').click();st(3)}
else if(m!=='world'){const o=[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id);if(!$('fin').hidden){did='fin';$('fiG').click()}else if(G.B&&G.B()&&m==='play'){window.__f=(window.__f||0)+1;if(window.__f>6){G.end();G.P().hp=100;G.act&&G.act('hit')}did='duel hp '+(G.B().hp|0)}else window.__f=0;st(12);did+=' '+o}
else{ if(!G.rpg.busy()&&c){const g=D.goal(id);
  if(c.k==='kill'){const q=D.mobs.filter(m=>m.st!=='die')[0];if(q){h.p.set(q.p.x+1.4,q.p.y,q.p.z);}D.gain&&0;window.__k=(window.__k||0)+1;if(window.__k%2===0){s.act[id].c++;did='kill+';if(s.act[id].c>=c.c)D.adv(id)}}
  else if(g){const d=Math.hypot(h.p.x-g.x,h.p.z-g.z);if(c.k!=='tail'&&(D.foes()||D.mobs.some(m=>m.st!=='die'&&m.rm!==1&&Math.hypot(m.p.x-h.p.x,m.p.z-h.p.z)<30))){for(const m of D.mobs)if(m.st!=='die'&&!m.gh&&Math.hypot(m.p.x-h.p.x,m.p.z-h.p.z)<40)m.hp=Math.min(m.hp,1);const q=D.mobs.filter(m=>m.st!=='die').sort((a,b)=>Math.hypot(a.p.x-h.p.x,a.p.z-h.p.z)-Math.hypot(b.p.x-h.p.x,b.p.z-h.p.z))[0];if(q&&c.k!=='tail'){h.p.set(q.p.x+1.3,q.p.y,q.p.z);h.dir&&h.dir.set(-1,0,0);did='hit '+q.k+' '+D.mobs.length;G.act('hit')}}
    else if(c.k==='tail'){if(d>26||d<13){const u=19/(d||1);h.p.set(g.x+(h.p.x-g.x)*u,g.y+.5,g.z+(h.p.z-g.z)*u)}did='tail '+d.toFixed(0)}
    else if(d>(c.k==='look'||c.k==='get'?.9:2.6)){(c.k==='look'||c.k==='get'?D.put(g.x-.6,g.z):D.put(g.x+1.6,g.z+1.2));did='goto '+d.toFixed(0)}
    else {if(D.nearL()){did='use '+D.nearL();if(c.k==='talk')D.speak(c.n);else D.use()}else did='at goal'}}
  }st(10)}
const g2=c&&D.goal&&(()=>{try{return D.goal(id)}catch(e){return 'ERR'+e.message}})();
await sl(40);return JSON.stringify({tag,k:c&&c.k,h:c&&c.h,m:m,did,b:G.rpg.busy(),c:(s.act[id]||{}).c,f:D.foes(),p:[h.p.x|0,h.p.y|0,h.p.z|0],g:g2&&[g2.x|0,g2.y|0,g2.z|0],lv:s.lv,rk:s.rk,fo:s.form,lk:s.lk})}"""
last='';n=0;same=0;prev=''
while time.time()-t0<LIM:
    o=json.loads(G.g.evaluate(STEP));k=o['tag']+o['m'];n+=1
    if k!=last: print(int(time.time()-t0),json.dumps(o,ensure_ascii=False),flush=True);last=k;same=0;G.shot(o['tag']+'_'+o['m']);print('      ',G.mem(),flush=True) if o['m'] in('cut','play') else None
    else:
        same+=1
        if same%25==0: print('   ...',same,json.dumps(o,ensure_ascii=False)[:330],flush=True)
        if same%200==0: G.shot('stuck_'+o['tag'])
        if same>(700 if '"tail"' in json.dumps(o) else 170): print('STUCK');break
    if o['tag'].startswith('-') and o['m']=='world' and same>12: print('END');break
print('ERR',G.err[:6]);print(ev("JSON.stringify([G.rpg.save().done,G.rpg.save().lv,G.rpg.save().rk,G.rpg.save().form,G.rpg.save().lk,G.rpg.save().eq])"))
m1=json.loads(ev("localStorage.getItem('wsh_world')"));m0=json.loads(main0);print('main changed:',{k:(m0.get(k),m1.get(k)) for k in set(m0)|set(m1) if m0.get(k)!=m1.get(k)})
G.sheet('/home/claude/work/t/ztour%d.png'%ST,5,.45);G.end()
