exec(open('emp.py').read())
ev("(()=>{const s=document.createElement('style');s.textContent='#gain,#qc,#toast,#banner{display:none!important}';document.head.append(s)})()")
def cam(n,js): G.shot(n,js="(()=>{const c=G.cam,D=G.rpg.dbg,h=D.hero(),o=D.galaxy().isles().find(o=>o.id==='emp'),F=D.galaxy().veil.userData.F,m=D.mobs.find(m=>m.m.model==='emperor');%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"%js)
G.g.evaluate("async()=>{const D=G.rpg.dbg,o=D.galaxy().isles().find(o=>o.id==='emp'),F=D.galaxy().veil.userData.F,h=D.hero();const {need}=await import('./cast.js');await need(['emperor']);h.p.set(o.x-F.x*8,o.y+1,o.z-F.z*8);h.gr=true;D.look(Math.atan2(-F.x,-F.z),.12);for(let i=0;i<40;i++){h.inv=1;h.hp=100;G.once(1/30,false)}}")
print(ev("(()=>{const m=G.rpg.dbg.mobs.find(m=>m.m.model==='emperor');return m?JSON.stringify([m.cp.nm,m.lv,Math.round(m.hp),m.st,m.p.toArray().map(v=>v|0)]):'no boss '+G.rpg.dbg.mobs.length})()"),G.err)
cam('island',"c.position.set(o.x-F.x*62+F.z*30,o.y+34,o.z-F.z*62-F.x*30);c.lookAt(o.x+F.x*12,o.y+12,o.z+F.z*12);c.fov=55")
cam('boss',"const a=Math.atan2(m.dir.x,m.dir.z)+.35;c.position.set(m.p.x+Math.sin(a)*11,m.p.y+4.2,m.p.z+Math.cos(a)*11);c.lookAt(m.p.x,m.p.y+4.4,m.p.z);c.fov=45")
A="(atk,t)=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.m.model==='emperor'),o=D.galaxy().isles().find(o=>o.id==='emp'),F=D.galaxy().veil.userData.F;h.hp=100;h.en=100;h.st='idle';h.p.set(o.x-F.x*8,m.p.y+.1,o.z-F.z*8);m.p.set(o.x+F.x*6,m.p.y,o.z+F.z*6);m.st='wind';m.atk=atk;m.t=.95;m.hit=0;m.al=99;D.look(Math.atan2(-F.x,-F.z)+.25,.16);for(let i=0;i<t*30;i++){h.hp=100;h.inv=0;if(i%30===0)m.cd=99;G.once(1/30,false);if(m.st==='chase')m.cd=99}return h.st+' '+m.st+' '+m.atk}"
for k,ts in (('erase',(.9,1.0)),('truth',(.6,)),('rift',(.45,.3)),('gaze',(1.25,)),('cage',(1.4,)),('domain',(1.6,))):
    for i,t in enumerate(ts):
        r=G.g.evaluate("([k,t,i])=>{const f="+A+";if(!i)return f(k,t);const D=G.rpg.dbg,h=D.hero();for(let j=0;j<t*30;j++){h.hp=100;G.once(1/30,false)}return 'more'}",[k,t,i]);G.shot(k+str(i));print(k,r,G.err[:2])
    G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.m.model==='emperor');for(let j=0;j<240;j++){h.hp=100;m.st='stun';m.t=-9;G.once(1/30,false)}}")
G.sheet('/home/claude/work/t/emp.png',cols=4,k=.46);G.end()
