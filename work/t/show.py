src=open('emp.py').read().replace('Game(1000,460,lvl=1','Game(900,1000,lvl=0')
exec(src)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#ctl *,#hud *,#say,#toast,#banner,#gain{opacity:0!important}';document.head.append(s)})()")
print(G.g.evaluate("""async()=>{const D=G.rpg.dbg,o=D.galaxy().isles().find(o=>o.id==='emp'),F=D.galaxy().veil.userData.F,h=D.hero();const {need}=await import('./cast.js');await need(['emperor']);h.p.set(o.x-F.x*22,o.y+1,o.z-F.z*22);h.gr=true;for(let i=0;i<70;i++){h.inv=1;h.hp=100;const m=D.mobs.find(m=>m.m.model==='emperor');if(m){m.st='chase';m.t=0;m.cd=99;m.p.set(o.x+F.x*8,m.p.y,o.z+F.z*8);m.dir.set(-F.x,0,-F.z)}G.once(1/30,false)}const m=D.mobs.find(m=>m.m.model==='emperor');return m?m.cp.nm:'none'}"""))
def cam(n,a,d,y,ly,f): G.shot(n,js="(()=>{const c=G.cam,D=G.rpg.dbg,m=D.mobs.find(m=>m.m.model==='emperor'),a=Math.atan2(m.dir.x,m.dir.z)+%s;c.position.set(m.p.x+Math.sin(a)*%s,m.p.y+%s,m.p.z+Math.cos(a)*%s);c.lookAt(m.p.x,m.p.y+%s,m.p.z);c.fov=%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"%(a,d,y,d,ly,f))
cam('front',.25,12,3.2,4,46);cam('face',-.35,6,6.2,6.2,34);
G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.m.model==='emperor');m.st2=1;m.wd=0;m.m.rage();m.m.roarT=0;for(let i=0;i<80;i++){h.inv=1;h.hp=100;m.st='chase';m.t=0;m.cd=99;G.once(1/30,false)}}")
cam('angry',.25,12,3.2,4,46);cam('back',2.7,12,4.2,3.8,46)
print(G.err);G.sheet('/home/claude/work/emperor-closeup.png',cols=2,k=.9);G.end()
