src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("'width':780,'height':390","'width':1000,'height':480")
body='''
    w=lambda ms:g.wait_for_timeout(ms); ev=g.evaluate; D='G.rpg.dbg.'
    S=lambda:ev("['home','pick','mapS','bag','tales','over'].filter(k=>!document.getElementById(k).hidden).join()+'/'+G.mode()")
    ev("document.getElementById('vs').click()"); w(500); print('vs',S()); ev("appBack()"); w(300); print('back',S())
    ev("document.getElementById('tb').click()"); w(300); ev("document.querySelector('#tlL .row').click()"); w(200); ev("appBack()"); w(200); print('tales',S()); ev("appBack()"); w(200); print('home',S())
    ev("G.enter()"); g.wait_for_function("G.mode()==='world'",timeout=120000); w(1500)
    for bo in ('choir','hush','queen','sleeper'):
        ev(f"(()=>{{const S={D}save();S.q=64;S.lv=50;const c={D}camps.find(c=>c.beast==='{bo}');c.t=0;{D}put(c.x+8,c.z+8);{D}look(.8,.16);{D}hero().hp=100}})()"); w(5500); ev(D+"hero().hp=100"); shot(bo)
    ev('appBack()'); w(400); print('bag',S()); shot('bag'); ev('appBack()'); w(300); print('world',S())
    ev(f"(()=>{{const m={D}mobs.find(m=>m.big);m.bk=99;const h={D}hero();h.p.set(m.p.x+m.r+1,m.p.y,m.p.z)}})()"); ev(D+"acts.hit()"); w(1600); shot('break'); print(ev(D+"mobs.filter(m=>m.big).map(m=>[m.st,m.bk])"))
    b.close()
'''
exec(head+body)
