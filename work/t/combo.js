async ([kind,n,rate,holdMs,stick,alive])=>{const D=G.rpg.dbg,h=D.hero(),sl=t=>new Promise(r=>setTimeout(r,t)),{need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');for(const c of D.camps)c.t=1e15;D.clearMobs();await need([mobModel(kind)]);D.put(-120,60);for(let i=0;i<30;i++)G.once(1/30,false);
const cp={x:h.p.x,z:h.p.z-6,r:'valley',ks:Array(n).fill(kind),n,lv:D.save().lv,tmp:'t',on:true,t:0};
const R={taps:0,blows:0,hits:0,hurt:0,maxc:0,seq:'',lat:[],st:{},ar:0,rise:0,dash:0,shot:0,dive:0,kill:0,ground:0,five:0,gaps:[]};let last='',lt=0,t=0,press=-1,pend=null,next=.5,up=-1,wasT=0,pc=0,air=0;
for(let k=0;k<n;k++){D.spawnMob(cp,k);const m=D.mobs.at(-1);m.p.set(h.p.x+(k-(n-1)/2)*2.5,h.p.y,h.p.z-5);m.st='chase';m.al=99}
const dt=1/60;while(t<30){t+=dt;h.hp=100;h.en=100;const ms=D.mobs.filter(m=>m.st!=='die');if(!alive)for(const m of ms){m.hp=m.mx}if(ms.length<n){D.spawnMob(cp,0);const m=D.mobs.at(-1);m.p.set(h.p.x+4,h.p.y,h.p.z-4);m.st='chase';m.al=99;R.kill++}
let m=ms.sort((x,y)=>x.p.distanceTo(h.p)-y.p.distanceTo(h.p))[0];if(m){const w=Math.atan2(h.p.x-m.p.x,h.p.z-m.p.z);if(!window.__yw)window.__yw=w;D.look(w,.2);G.mv.x=0;G.mv.y=stick?-1:0}
if(t>=next){next=t+1/rate*(.85+Math.random()*.3);R.taps++;const st0=h.st+(h.st==='atk'?h.combo:'');G.act('hit');G.btn.hit=true;up=t+holdMs/1000;if(pend===null)pend=t}if(up>0&&t>=up){G.btn.hit=false;up=-1}
const hpA=ms.map(m=>m.hp),b0=h.B,t0=h.t,s0=h.st;G.once(dt,false);const now=h.st==='atk'?'A'+(h.B&&h.B.c||'')+h.combo:h.st;R.st[h.st]=(R.st[h.st]||0)+dt;
if(h.st==='atk'&&(s0!=='atk'||h.t<t0)){R.blows++;R.seq+=(h.B.launch?'R':h.B.go?'K':h.B.slam?'D':h.combo);if(h.B.launch)R.rise++;if(h.combo===5)R.five++;if(pend!==null){R.lat.push(t-pend);pend=null}}
else if(h.st!==s0&&['dash','shot','dive','hurt'].includes(h.st)){R[h.st]++;R.seq+={dash:'-',shot:'s',dive:'v',hurt:'x'}[h.st];if(h.st!=='hurt'&&pend!==null){R.lat.push(t-pend);pend=null}}
if(!h.gr)air+=dt;R.top=Math.max(R.top||0,+(h.p.y-(window.FY??=h.p.y)).toFixed(1));if(ms.some((m,i)=>m.hp<hpA[i]))R.hits++}
G.btn.hit=false;G.mv.y=0;R.lat.sort((a,b)=>a-b);R.lat={med:+(R.lat[R.lat.length>>1]*1000).toFixed(0),p90:+(R.lat[R.lat.length*.9|0]*1000).toFixed(0)};R.air=+air.toFixed(1);for(const k in R.st)R.st[k]=+R.st[k].toFixed(1);delete R.gaps;return JSON.stringify(R)}
