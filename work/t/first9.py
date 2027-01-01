from h import *
import sys
W,H=[int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x')]
G=Game(W,H,lvl=0,save=None); ev=G.ev; G.g.wait_for_timeout(400); G.shot('home'); ev("document.getElementById('go').click()")
seen=[]; last=''
for i in range(1400):
    m=ev("[G.mode(),!!(G.cut()&&G.cut().acts),document.getElementById('load').hidden,[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id).join(),!!(G.rpg.dbg.pro&&G.rpg.dbg.pro()),G.rpg.dbg.pro()&&G.rpg.dbg.pro().i]")
    k=str(m)
    if m[4] or m[0]!='world': idle=0
    if k!=last: print(i,k); last=k; seen.append(k)
    if not m[2]: G.g.wait_for_timeout(200); G.step(.1,fps=10); continue
    if m[0]=='cut':
        G.step(.4,fps=10); c=ev("G.cut()?G.cut().i:-1")
        if (m[1],c) not in seen and (m[1] or c%3==0): seen.append((m[1],c)); G.step(.5,fps=10); G.shot('c%d'%i)
        G.step(1.2,fps=10); continue
    if m[0]=='talk': G.step(.4,fps=10); (G.shot('t%d'%i) if m[5] not in seen else 0); seen.append(m[5]); ev("document.getElementById('talk').click()"); continue
    if m[4]:
        G.step(.5,fps=15)
        if ('p',m[5]) not in seen: seen.append(('p',m[5])); G.step(.4); G.shot('p%s'%m[5])
        ev("(()=>{const D=G.rpg.dbg,h=D.hero();const q=D.mobs.filter(q=>q.st!=='die')[0];if(q){h.p.x=q.p.x+1.6;h.p.z=q.p.z;h.dir.set(-1,0,0);h.hp=100;G.act('hit');G.btn.hit=false;if(q.big||1)q.hp=Math.min(q.hp,q.mx*.6)}else{const p=D.pro();if(p&&p.c){h.p.x+=(p.c.x-h.p.x)*.3;h.p.z+=(p.c.z-h.p.z)*.3}}})()")
        if m[5]==6: ev("G.act('s1');G.act('beam')")
        continue
    idle=globals().get('idle',0)+1; G.step(.3,fps=10); G.g.wait_for_timeout(250)
    if idle>45: G.step(1.5); G.shot('w'); break
print(len(G.names),G.err[:4]); G.sheet(cols=5,k=.5); G.end()
