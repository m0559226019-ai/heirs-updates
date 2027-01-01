src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("'width':780,'height':390","'width':960,'height':480")
body='''
    w=lambda ms:g.wait_for_timeout(ms); D='G.rpg.dbg.'; ev=g.evaluate
    ev("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(2500)
    M=ev("(async()=>{const m=await import('./saga.js');return m.MAIN.map(q=>[q.id||'',q.s.map(s=>s.k)])})()")
    def go(k,skip=0):
        for i,(nm,s) in enumerate(M):
            if k in s:
                if skip: skip-=1; continue
                ev(f"(()=>{{const S={D}save();S.q={i};S.act={{m:{{s:{s.index(k)},c:0}}}};S.lv=30;S.tr='m'}})()"); return nm
    for k in ('wave','race','seq','look'):
        go(k); ev(f"(()=>{{const p={D}goal('m');{D}put(p.x+(('{k}'==='seq')?-3:'{k}'==='look'?4:0),p.z+('{k}'==='race'?3:0));{D}look(.4,.25);{D}hero().hp=100}})()"); w(4200)
        if k=='wave':
            print('wave mobs',ev(D+"mobs.length")); shot(k)
            for c in range(3):
                ev(f"{D}mobs.forEach(m=>m.hp=1)"); 
                for i in range(60):
                    ev(f"(()=>{{const m={D}mobs.find(m=>m.st!=='die');const h={D}hero();h.hp=100;if(m){{h.p.set(m.p.x+1,m.p.y,m.p.z);h.dir.set(-1,0,0);{D}mobs.forEach(m=>m.hp=1)}}}})()"); ev(D+"acts.hit()"); w(160)
                    a=ev(D+"save().act.m"); 
                    if not a or a['c']>c or a['s']!=1: break
                print('after wave',c,a)
        elif k=='race':
            shot(k)
            for i in range(40):
                r=ev(f"(()=>{{const r={D}run.m;if(!r)return null;const q=r.p[Math.max(0,r.i)];{D}hero().p.set(q[0],q[1]-1,q[2]);return [r.i,r.p.length,r.left]}})()"); w(170)
                if not r: break
            print('race done',i,ev(D+"save().act.m"))
        elif k=='seq':
            shot(k); 
            for rd in range(3):
                ev("document.getElementById('use').click()") if 0 else ev(D+"acts.use()"); w(4600)
                for z in range(12):
                    r=ev(f"(()=>{{const r={D}run.m;if(!r||!r.on)return null;const q=r.s[r.seq[r.k]].p;{D}hero().p.set(q.x+1.2,q.y,q.z);return r.k}})()")
                    if r is None: break
                    w(600); ev(D+"acts.use()"); w(200)
                w(1300); print('seq',rd,ev(D+"save().act.m"),ev(D+"save().q"))
        else: shot(k)
    for bo in ('moon','sleeper','hush','choir'):
        ev(f"(()=>{{const S={D}save();S.q=64;const c={D}camps.find(c=>c.beast==='{bo}');c.t=0;{D}put(c.x+9,c.z+9);{D}look(.8,.12);{D}hero().hp=100}})()"); w(6500); ev(D+"hero().hp=100"); shot(bo); print(bo,ev(D+"mobs.filter(m=>m.big).map(m=>[m.cp.beast,m.lv,m.st,m.atk])"))
    ev(f"(()=>{{const S={D}save();S.q=1}})()"); ev(D+"adv('m')")
    b.close()
'''
exec(head+body)
