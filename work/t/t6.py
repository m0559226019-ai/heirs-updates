src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0]
body='''
    w=lambda ms:g.wait_for_timeout(ms); D='G.rpg.dbg.'
    ev=g.evaluate
    F=lambda k:ev("(async()=>{const m=await import('./saga.js');for(let i=0;i<m.MAIN.length;i++){const j=m.MAIN[i].s.findIndex(s=>s.k==='%s');if(j>=0)return [i,j]}})()"%k)
    DU=F('duel');BE=F('beast');print('duel',DU,'beast',BE)
    ev("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(3000)
    ev(D+"speak('zahra')");w(2500);shot('talk')
    for i in range(30):
        if ev("G.mode()")!='talk':break
        ev("document.getElementById('talk').click()");w(60)
    print('step',ev(D+"save().act.m"))
    ev(f"(()=>{{const c={D}camps.find(q=>q.r==='valley'&&q.ks.includes('hound'));{D}put(c.x+7,c.z+7);{D}look(.8,.25)}})()");w(5000)
    for i in range(14): ev(D+"acts.hit()");w(350)
    shot('fight');print(ev(f"({{hp:{D}hero().hp|0,mobs:{D}mobs.map(m=>[m.k,m.hp|0,m.st])}})"))
    ev(D+"hero().hp=100;"+D+"hero().en=100;"+D+"acts.beam()");w(4200);shot('beam')
    ev(D+"save().form=1;"+D+"hero().maxForm=1;"+D+"hero().core=100;"+D+"hero().st='idle';"+D+"hero().hp=100;"+D+"acts.form()");w(5500);shot('form')
    ev(D+f"save().q={BE[0]};"+D+f"save().act.m={{s:{BE[1]},c:0}};"+D+"save().lv=8;"+D+"hero().hp=100;"+D+"put(150,-138);"+D+"look(0,.2)");w(7000);shot('beast')
    ev(D+"openMap()");w(1500);shot('map');ev("document.getElementById('mapX').click()")
    ev(D+"openBag()");w(1000);shot('bag');ev("document.getElementById('bagX').click()")
    for i in range(80):
        ev(f"{D}mobs.forEach(m=>m.big&&(m.hp=Math.min(m.hp,40)));{D}hero().hp=100;{D}acts.hit()");w(250)
        if ev(D+"save().be.length"):break
    w(1500);print('beast',ev(D+"save().be"),ev(D+"save().act.m"))
    ev(D+f"save().q={DU[0]};"+D+f"save().act.m={{s:{DU[1]},c:0}};(()=>{{const p="+D+"goal('m');"+D+"put(p.x+3,p.z)})()");w(2000);ev(D+"duel()");w(2500);print(ev("G.mode()"))
    for i in range(20):
        if ev("G.mode()")!='talk':break
        ev("document.getElementById('talk').click()");w(60)
    w(3000);shot('duel')
    for i in range(80):
        if ev("G.mode()")!='play':break
        ev("G.P().hp=100;G.end();G.act('hit')");w(250)
    g.wait_for_function("G.mode()==='talk'",timeout=90000)
    for i in range(20):
        if ev("G.mode()")!='talk':break
        ev("document.getElementById('talk').click()");w(100)
    g.wait_for_function("G.mode()==='world'",timeout=90000);w(3000);shot('back');print('after duel',ev(D+"save().q"),ev(D+"save().act.m"))
    print('sound',snd)
    b.close()
'''
exec(head+body+src.split("    b.close()\n")[1])
