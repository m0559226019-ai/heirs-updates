src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0]
body='''
    w=lambda ms:g.wait_for_timeout(ms); D='G.rpg.dbg.'
    ev=g.evaluate
    ev("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(3000)
    ev(D+"speak('zahra')");w(2500);shot('talk')
    for i in range(30):
        if ev("G.mode()")!='talk':break
        ev("document.getElementById('talk').click()");w(60)
    print('step',ev(D+"save().act.m"))
    ev(D+"save().q=3;"+D+"save().act.m={s:1,c:0};"+D+"put(190,76)");w(2000);ev(D+"duel()");w(2500);print(ev("G.mode()"))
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
    b.close()
'''
exec(head+body+src.split("    b.close()\n")[1])
