import sys,os,json; os.environ['GDIR']=sys.argv[1]; sys.path.insert(0,'/home/claude/work/t'); os.chdir('/home/claude/work/t')
from h import *; from fgt import S0
new=sys.argv[2]=='n'; S=S0(78);S.update(hr=10,fl=1,ka=1,rk=7,wk=255); 
if new:S['wd']=1
G=Game(360,170,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
r=G.g.evaluate("""async([K])=>{const D=G.rpg.dbg,L=D.LY,h=D.hero(),grow=await import('./grow.js'),mm=await import('./mobs.js'),c=await import('./cast.js'),pw=await import('./power.js').catch(()=>({}));for(const q of D.camps)q.t=1e15;
const ids=Object.keys(grow.LAD).filter(k=>grow.LAD[k].en>0||grow.LAD[k].k==='skill'||grow.LAD[k].rl);const sv=D.save();sv.lk=ids.filter(k=>grow.LAD[k].rl);await c.need(['hound','golem',mm.mobModel(null,'kirin'),mm.mobModel(null,'salaf')]);
// flat and sloping stands
const gr=(x,z)=>Math.hypot(L(x+4,z)-L(x-4,z),L(x,z+4)-L(x,z-4))/8;const R=(s=>()=>(s=s*16807%2147483647)/2147483647)(5);const find=(lo,hi)=>{for(let i=0;i<90000;i++){const x=(R()-.5)*1000*K,z=(R()-.5)*1000*K;if(L(x,z)<4)continue;let ok=1;for(let a=0;a<8&&ok;a++)for(const r of [0,9,18]){const g=gr(x+Math.cos(a*.785)*r,z+Math.sin(a*.785)*r);if(g<lo||g>hi)ok=0}if(ok)return[x,z]}return null};
const places={flat:find(0,.12)||find(0,.25),slope:find(.35,.85)};const out={places,ids,r:{}};
const use=['shot','beam','horn','snatch','rain','rift','flurry','wings','sword','karm','wamid','dbreath','dawn','vthunder','mount','gale'].filter(k=>grow.LAD[k]);out.ids=use;
const cases=[['hound',null,18,0],['hound',null,26,0],['hound',null,10,9],['hound',null,10,-9],['golem','kirin',24,0],['golem','kirin',34,0],['golem','kirin',20,10],['golem','kirin',20,-10],['live','kirin',18,0],['live',null,10,0]];
const pl='flat';for(const [k0,b,d,dy] of cases){const k=k0==='live'?(b?'golem':'hound'):k0,key=(k0==='live'?'LIVE ':'')+(b||k)+d+(dy?'y'+dy:'');out.r[key]={};for(const id of use){D.clearMobs();D.put(...places.flat);h.hp=100;h.core=100;const P=h.p.clone();D.spawnMob({x:P.x,z:P.z+d,r:'valley',ks:[k],n:1,lv:50,tmp:'co',on:true,t:0,...(b?{...D.BEAST.kirin,beast:b,nm:b,x:P.x,z:P.z+d,lv:60}:{})},0);const m=D.mobs.at(-1);const hold=()=>{m.p.set(P.x,L(P.x,P.z+d)+(dy>0?dy:0),P.z+d);if(dy<0){h.p.y=L(P.x,P.z)-dy;h.v.y=0}};hold();m.al=99;m.hp=m.mx=1e9;h.dir.set(.6,0,.8);for(let i=0;i<(k0==='live'?40:2);i++){if(k0!=='live'){m.st='idle';hold()}h.hp=100;G.once(1/30,false)}const h0=m.hp;h.en=100;for(let t=0;t<20&&!['idle','shot'].includes(h.st);t++)G.once(1/30,false);if(id==='shot'||id==='beam'){h.en=100;G.act(id==='shot'?'shot':'beam')}else D.cast(id);const cst=h.st;let hp1=m.hp;for(let i=0;i<150;i++){h.hp=100;if(k0!=='live'){if(m.st!=='stun')m.st='idle';m.t=0;hold()}G.once(1/30,false)}out.r[key][id]=[cst,Math.round(h0-m.hp)]}}
out.dbg=Object.keys(D).join(' ');return JSON.stringify(out)}""",[2.5 if new else 1])
o=json.loads(r);print(o['places'],len(o['ids']));print(o['dbg'][:600]);ks=list(o['r'])
print(' '*9,' | '.join(ks))
for i in o['ids']: print(i.ljust(9),' | '.join(str(o['r'][k][i][1])+('' if o['r'][k][i][0] in('sk','shot','beamup') else '('+o['r'][k][i][0]+')') for k in ks))
print(G.err[:3]);G.end()
