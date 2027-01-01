exec(open('emp.py').read())
ev("(()=>{const s=document.createElement('style');s.textContent='#gain,#qc,#toast,#banner{display:none!important}.bare :is(#ctl,#hud,#wh,#qs,#mini,#mnB,#cor,#btns,#lft,#say,#sting,#low),.bare :is(#ctl,#hud) *{opacity:0!important}';document.head.append(s)})()")
def shot(n,js=None): G.shot(n,js=("(()=>{const c=G.cam,D=G.rpg.dbg,h=D.hero(),F=D.galaxy().veil.userData.F,m=D.mobs.find(m=>m.m.model==='emperor');%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"%js) if js else None)
G.g.evaluate("async()=>{const D=G.rpg.dbg,o=D.galaxy().isles().find(o=>o.id==='emp'),F=D.galaxy().veil.userData.F,h=D.hero();const {need}=await import('./cast.js');await need(['emperor']);h.p.set(o.x-F.x*8,o.y+1,o.z-F.z*8);h.gr=true;for(let i=0;i<30;i++){h.inv=1;h.hp=100;G.once(1/30,false)}}")
FN="([atk,t,dist,yo,pi])=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.m.model==='emperor'),o=D.galaxy().isles().find(o=>o.id==='emp'),F=D.galaxy().veil.userData.F;h.hp=100;h.en=100;h.st='idle';h.clip=null;h.v.set(0,0,0);h.p.set(o.x-F.x*dist,m.p.y+.1,o.z-F.z*dist);m.p.set(o.x+F.x*6,m.p.y,o.z+F.z*6);m.st='wind';m.atk=atk;m.t=.95;m.gl=1;m.hit=0;m.al=99;D.look(Math.atan2(-F.x,-F.z)+yo,pi);for(let i=0;i<t*30;i++){h.hp=100;h.inv=t>1.3&&i<t*30-2?1:0;if(m.st==='chase')m.cd=99;G.once(1/30,false)}return m.atk+' '+m.st}"
def do(k,t,dist=9,yo=.3,pi=.10):
    print(G.g.evaluate(FN,[k,t,dist,yo,pi]),end=' ');shot(k)
    G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.m.model==='emperor');for(let j=0;j<250;j++){h.hp=100;h.inv=1;m.st='stun';m.t=-9;G.once(1/30,false)}}")
ev("document.documentElement.classList.add('bare')")
G.g.evaluate("()=>{const D=G.rpg.dbg,m=D.mobs.find(m=>m.m.model==='emperor');m.st='chase';m.t=0;m.cd=99;m.gl=0;for(let j=0;j<40;j++){m.t=0;D.hero().hp=100;D.hero().inv=1;G.once(1/30,false)}}")
shot('boss',"const a=Math.atan2(m.dir.x,m.dir.z)+.3;c.position.set(m.p.x+Math.sin(a)*9.5,m.p.y+3.4,m.p.z+Math.cos(a)*9.5);c.lookAt(m.p.x,m.p.y+4.3,m.p.z);c.fov=52")
do('erase',1.8);do('gaze',1.1,12,.15,.02);do('cage',1.6,9,.4,.16);do('rift',.42);do('domain',1.6,9,.4,.3)
G.g.evaluate("()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.m.model==='emperor'),F=D.galaxy().veil.userData.F;h.st='idle';h.dir.set(F.x,0,F.z);m.st='stun';m.t=-9;h.p.set(m.p.x-F.x*11,m.p.y,m.p.z-F.z*11);D.look(Math.atan2(-F.x,-F.z)+.6,.12);for(const k in D.cds)D.cds[k]=0;h.en=100;D.cast('dawn');for(let i=0;i<34;i++){h.inv=1;D.mobs.forEach(m=>{m.st='stun';m.t=-9});G.once(1/30,false)}}");shot('dawn')
print(G.err)
for a,b in (('boss','x_emp'),):
    im=cv2.imread([n for n in G.names if n.endswith('boss.png')][0]);h,w=im.shape[:2];hh=int(w*250/480);y=max(0,(h-hh)//2) if hh<h else 0
    if hh>h: ww=int(h*480/250);im=im[:,(w-ww)//2:(w+ww)//2]
    else: im=im[y:y+hh]
    im=cv2.resize(im,(480,250),interpolation=cv2.INTER_AREA);cv2.imwrite('/home/claude/work/www/pic/x_emp.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84]);q=cv2.GaussianBlur(im,(0,0),4);q=(q*0.16).astype('uint8');cv2.imwrite('/home/claude/work/www/pic/x_empq.webp',q,[cv2.IMWRITE_WEBP_QUALITY,80])
G.sheet('/home/claude/work/emperor-fight.png',cols=2,k=.8);G.end()
